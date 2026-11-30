import assert from 'node:assert/strict';
import { mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { runAssetQa } from '../plugins/game-development/skills/game-rendering/scripts/blender-asset-qa.mjs';

async function fixture(t, brokenBehavior) {
  const root = await mkdtemp(join(tmpdir(), 'asset-qa-test-'));
  const shipped = join(root, 'shipped.glb');
  const candidate = join(root, 'candidate.glb');
  const blender = join(root, 'fake-blender');
  const previousBlender = process.env.BLENDER;
  t.after(async () => {
    if (previousBlender === undefined) delete process.env.BLENDER;
    else process.env.BLENDER = previousBlender;
    await rm(root, { recursive: true, force: true });
  });
  await writeFile(shipped, 'approved');
  await writeFile(candidate, 'revised');
  await writeFile(
    blender,
    '#!/bin/sh\nif [ "$1" = "--version" ]; then echo "Blender test"; else echo \'@@JSON@@{"pass":true,"errors":[],"warnings":[]}\'; fi\n',
    { mode: 0o755 },
  );
  process.env.BLENDER = blender;
  const calls = [];
  const out = join(root, 'results');
  const adapter = {
    name: 'asset-qa-test',
    output: () => out,
    configure: () => ({
      shipped,
      validator: {
        validateBytes: () => ({ issues: { numErrors: 0 }, info: { totalTriangleCount: 3 } }),
      },
      makeCandidate: () => assert.fail('caller supplied the candidate'),
      makeBroken: (bytes) => Buffer.concat([bytes, Buffer.from('-broken')]),
      checkOffline: (variants) => {
        assert.deepEqual(Object.keys(variants), ['baseline', 'candidate', 'broken']);
        calls.push('offline');
      },
      open: () => ({
        probe(name, entry) {
          calls.push('probe:' + name);
          if (name === 'broken') return brokenBehavior();
          return entry.bytes.toString();
        },
        isExpectedFailure: (error) => error.message === 'missing socket',
        compare(baseline, revision) {
          assert.equal(baseline, 'approved');
          assert.equal(revision, 'revised');
          calls.push('compare');
        },
        capture: (name) => calls.push('capture:' + name),
        sheet() {
          calls.push('sheet');
          return { sheet: join(out, 'pair.png') };
        },
        close: () => calls.push('close'),
      }),
    }),
  };
  return { adapter, calls, shipped, out, candidate, args: ['--baseline', shipped, '--candidate', candidate] };
}

test('checks broken binding before capture and keeps caller inputs intact', async (t) => {
  const f = await fixture(t, () => { throw new Error('missing socket'); });
  const report = JSON.parse(await readFile(await runAssetQa(f.adapter, f.args), 'utf8'));
  assert.deepEqual(f.calls, [
    'offline', 'probe:broken', 'probe:baseline', 'probe:candidate', 'compare',
    'capture:baseline', 'capture:candidate', 'sheet', 'close',
  ]);
  assert.equal(report.negative.imageRequests, 0);
  assert.equal(report.sheet, join(f.out, 'pair.png'));
  assert.equal(report.stages.candidate.triangles, 3);
  assert.equal(await readFile(f.shipped, 'utf8'), 'approved');
  assert.equal(await readFile(f.candidate, 'utf8'), 'revised');
  await assert.rejects(runAssetQa(f.adapter, f.args), { code: 'EEXIST' });
});

test('fails before capture if the negative probe errors for the wrong reason', async (t) => {
  const f = await fixture(t, () => { throw new Error('renderer startup failed'); });
  await assert.rejects(runAssetQa(f.adapter, f.args), /renderer startup failed/);
  assert.deepEqual(f.calls, ['offline', 'probe:broken', 'close']);
  assert.match(await readFile(join(f.out, 'failed.json'), 'utf8'), /renderer startup failed/);
});

test('fails before capture if the broken asset unexpectedly passes', async (t) => {
  const f = await fixture(t, () => undefined);
  await assert.rejects(runAssetQa(f.adapter, f.args), /Broken asset unexpectedly passed/);
  assert.deepEqual(f.calls, ['offline', 'probe:broken', 'close']);
});
