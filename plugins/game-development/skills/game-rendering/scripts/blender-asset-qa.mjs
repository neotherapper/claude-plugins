import assert from 'node:assert/strict';
import { execFile } from 'node:child_process';
import { createHash } from 'node:crypto';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { homedir } from 'node:os';
import { dirname, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { parseArgs, promisify } from 'node:util';

const exec = promisify(execFile);
const requiredInputs = ['baseline', 'candidate', 'broken'];

export function sha256(bytes) {
  return createHash('sha256').update(bytes).digest('hex');
}

export async function runAssetQa(adapter, args = process.argv.slice(2)) {
  const { values } = parseArgs({
    args,
    options: {
      ...adapter.options,
      out: { type: 'string' },
      baseline: { type: 'string' },
      candidate: { type: 'string' },
      negative: { type: 'boolean' },
    },
  });
  assert.equal(Boolean(values.baseline), Boolean(values.candidate), 'Supply baseline and candidate together.');
  const config = await adapter.configure(values);
  const out = resolve(values.out ?? adapter.output());
  const shipped = resolve(config.shipped);
  const baseline = resolve(values.baseline ?? shipped);
  const candidate = values.candidate && resolve(values.candidate);
  const sourceFiles = new Map();
  for (const path of new Set([shipped, baseline, ...(candidate ? [candidate] : [])])) {
    sourceFiles.set(path, await readFile(path));
  }

  // A new output directory prevents stale reports and makes staging safe to retry.
  await mkdir(dirname(out), { recursive: true });
  await mkdir(out);
  const report = (name, value) =>
    writeFile(resolve(out, name + '.json'), JSON.stringify(value, null, 2) + '\n');
  const run = async (tool, argv, filename, options = {}) => {
    let result;
    try {
      result = await exec(tool, argv, {
        timeout: 180_000,
        maxBuffer: 8 * 1024 * 1024,
        ...options,
      });
    } catch (error) {
      await writeFile(resolve(out, filename), (error.stdout ?? '') + (error.stderr ?? ''));
      throw new Error(`${tool} failed. See ${resolve(out, filename)}`, { cause: error });
    }
    const output = result.stdout + result.stderr;
    await writeFile(resolve(out, filename), output);
    return output;
  };
  const started = performance.now();
  let runtime;
  const negative = async (entry) => {
    let failure;
    try {
      await runtime.probe('broken', entry);
    } catch (error) {
      if (!runtime.isExpectedFailure(error)) throw error;
      failure = error;
    }
    assert.ok(failure, 'Broken asset unexpectedly passed the runtime contract.');
    const evidence = { error: failure.message, imageRequests: 0 };
    await report('negative', evidence);
    return { failure, evidence };
  };

  try {
    const blender = process.env.BLENDER ?? 'blender';
    const qa = resolve(
      process.env.BLENDER_QA_SCRIPT ??
        resolve(homedir(), '.codex/skills/blender-asset-qa/scripts/qa_check.py'),
    );
    const tools = { blender: (await run(blender, ['--version'], 'blender-version.log')).split('\n')[0] };
    const inputs = { baseline: sourceFiles.get(baseline), candidate: sourceFiles.get(candidate) };
    const edit = inputs.candidate
      ? { kind: 'supplied GLB pair', baseline, candidate }
      : await config.makeCandidate(Buffer.from(inputs.baseline));
    inputs.candidate ??= edit.bytes;
    inputs.broken = await config.makeBroken(Buffer.from(inputs.candidate));
    const staged = {};
    for (const name of requiredInputs) {
      const bytes = inputs[name];
      const file = resolve(out, `${name}.glb`);
      await writeFile(file, bytes, { flag: 'wx' });
      const validator = await config.validator.validateBytes(new Uint8Array(bytes), { uri: file });
      await report(`${name}-validator`, validator);
      assert.equal(validator.issues.numErrors, 0, `${name} glTF errors`);
      const log = await run(
        blender,
        [
          '-b', '--factory-startup', '--python-exit-code', '1',
          '--python-expr',
          `import bpy; bpy.ops.import_scene.gltf(filepath=${JSON.stringify(file)})`,
          '-P', qa, '--', '--profile', 'game', ...(config.blenderArgs ?? []),
        ],
        `${name}-blender.log`,
      );
      const marker = '@@JSON@@';
      const machineLine = log.split('\n').find((line) => line.startsWith(marker));
      assert.ok(machineLine, `Missing Blender JSON for ${name}`);
      const blend = JSON.parse(machineLine.slice(marker.length));
      assert.ok(Array.isArray(blend.errors) && Array.isArray(blend.warnings), `Invalid Blender findings for ${name}`);
      await report(`${name}-blender`, blend);
      staged[name] = {
        bytes, file, sha256: sha256(bytes), triangles: validator.info.totalTriangleCount, validator, blend,
      };
    }
    const offline = await config.checkOffline(staged);
    runtime = await config.open({ out, report, run, sha256, staged, values });
    const negativeResult = await negative(staged.broken);
    if (values.negative) throw negativeResult.failure;

    const approved = await runtime.probe('baseline', staged.baseline);
    const proposed = await runtime.probe('candidate', staged.candidate);
    const comparison = await runtime.compare(approved, proposed);
    const captureStart = performance.now();
    const before = await runtime.capture('baseline', staged.baseline, approved);
    const after = await runtime.capture('candidate', staged.candidate, proposed);
    const captureSeconds = (performance.now() - captureStart) / 1000;
    const sheetStart = performance.now();
    const visual = await runtime.sheet(before, after);
    const sheetSeconds = (performance.now() - sheetStart) / 1000;
    const originals = {};
    for (const [path, bytes] of sourceFiles) {
      const expected = sha256(bytes);
      assert.equal(sha256(await readFile(path)), expected, `Input changed outside staging: ${path}`);
      originals[path] = expected;
    }
    const { bytes: _fixtureBytes, ...editDetails } = edit;
    const receipt = {
      schema: 1,
      status: 'passed',
      adapter: adapter.name,
      checkout: process.cwd(),
      inputs: originals,
      tools: { ...tools, ...runtime.tools },
      edit: editDetails,
      stages: Object.fromEntries(
        Object.entries(staged).map(([name, entry]) => [
          name,
          { file: entry.file, sha256: entry.sha256, bytes: entry.bytes.length, triangles: entry.triangles },
        ]),
      ),
      offline,
      negative: negativeResult.evidence,
      ...comparison,
      ...visual,
      captureSeconds,
      sheetSeconds,
      machineSeconds: (performance.now() - started) / 1000,
    };
    const completedRuntime = runtime;
    runtime = undefined;
    await completedRuntime.close();
    await report('pass', receipt);
    await config.afterPass?.(out, receipt);
    return resolve(out, 'pass.json');
  } catch (error) {
    await report('failed', { error: error.message, stack: error.stack });
    throw error;
  } finally {
    await runtime?.close();
  }
}

if (import.meta.main) {
  const [flag, file, ...args] = process.argv.slice(2);
  try {
    assert.ok(
      flag === '--adapter' && file,
      'Usage: node blender-asset-qa.mjs --adapter /path/to/adapter.mjs [--baseline FILE --candidate FILE] [--out DIR]',
    );
    const { default: adapter } = await import(pathToFileURL(resolve(file)));
    console.log(await runAssetQa(adapter, args));
  } catch (error) {
    console.error(error.stack ?? error);
    process.exitCode = 1;
  }
}
