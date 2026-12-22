---
name: product-plan
description: "Create and keep one plan for each product: an app, a game or a YouTube channel. Use when the user says 'plan this app', 'plan this game', 'plan my channel', 'update the plan for', 'new experiment for', 'close the experiment', 'what needs me', or asks for a product's roadmap, personas, user stories, competitors or ways to earn. Not for judging whether an idea is worth building (use evaluate), finding ideas (use generate), or planning a coding task."
license: MIT
metadata:
  version: "0.3.0"
---

# Product Plan

> Paths in this skill are relative to the folder that contains this SKILL.md. Resolve them to absolute paths before reading a file or running a script.

The reader of your pages is one busy person who builds small products alone and wants to earn from them. Write plain words, no jargon and no padding.

## Settings

Read the file named by `$IDEA_FORGE_CONFIG`, or `~/.config/idea-forge/config.yaml`.

```yaml
plans_repo: ~/plans              # repository that holds the plans
plans_copy: ~/plans-copy         # read-only copy that the script keeps
work_home: ~/plans-work          # work folders
numbers_home: ~/plans-numbers    # private figures
checker: ~/plans/tools/hq        # folder of the hq script
save_to: plans-inbox             # main only after the user says so
```

`<checker>` below is the `checker` value. Run the script as `node <checker>/bin/hq.mjs <command>`.

**Without this file:** never assume the current folder, which may be public. If the user named a folder for plans, use it. If not, write into a new temporary folder (`mktemp -d`), and make "Where should plans be kept?" one of your questions. Keep no figures. Follow the format by hand: same file paths, checked by eye against `references/plan-format.md`. There is nothing to save with: end by giving the folder. If the user then names another folder, move the files there.

**Settings but the script does not run:** say what failed, follow the format by hand in a new folder under `work_home`, and say the check did not run.

## Plan a product

For "plan this app", "plan this game" or "plan my channel".

1. **Look for what exists:** the plans copy (`ideas/index.md`, then that product's folder; if the copy is not there yet, `open` in step 3 makes it), the product's code folder, and documents the user names. Read the newest file first. When two disagree, say so in your reply and do not pick silently. If the product already has a `PLAN.md`, go to "Update a plan".
2. **Look at rivals** for about ten minutes: the three closest, what they do, what they charge, how recent. Keep a link and date for each. Without web search, write "Closest rival: rivals not checked yet" under "The promise" and never name rivals or prices from memory.
3. **Open a work folder:** `node <checker>/bin/hq.mjs open <slug>`. It prints the folder. The slug is lowercase with hyphens; reuse the product's existing one. If it returns an unfinished folder with a plan in it, continue from that plan.
4. **Write only `ideas/<slug>/PLAN.md`,** one page. Open `references/plan-format.md`, and `references/app.md`, `references/game.md` or `references/youtube.md` for the kind.
   - Under "The promise", one line names the closest rival and why someone would still choose this.
   - Fill in what the user did not say and mark it "our guess".
   - `next` is one step that can be done this week.
   - Put your questions in `waiting_on_owner`, so they are not lost.
5. **Check:** `node <checker>/bin/hq.mjs check <work folder> --partial`. Fix every error.
6. **Show the page and stop.** Start with who pays and the next step, then the whole page in your reply. Name any documents that disagree. Ask at most three questions, all at once, only ones whose answer would change the plan. Then end your turn. Do not research more, write other files or save.
7. **After the answer:**
   - Open the same folder again (`node <checker>/bin/hq.mjs open <slug>`), put the answers in, and remove the answered items from `waiting_on_owner`. Only if they say they checked the page, add `verified: [{by: human:owner, at: "<now>"}]` to `PLAN.md`, never to files they have not seen.
   - Research deeper.
   - Run the three reviews in `references/reviews.md`.
   - Write only the other files that a decision needs (see the file for the kind).
   - Check, save, and report in a few lines.

## Save

```bash
node <checker>/bin/hq.mjs save <work folder> -m "docs(plans): add <title> plan"
```

The message holds no figures and no keys. Saving uploads to the branch named in `save_to`.

| It says | Do |
|---|---|
| Saved, or unchanged | Report where it went |
| Errors | Fix the named file, save again |
| Someone changed this file | `open <slug> --new`, add your changes to the new folder, save that |
| Others kept saving | Run the same command again |
| GitHub refused, or could not be reached | See "If saving is not possible here" |

## Update a plan

For "update the plan for".

1. `node <checker>/bin/hq.mjs open <slug>`. An unfinished work folder comes back by itself; read what is in it before you change it.
2. Compare the plan with the code, the results and newer documents.
3. Correct it in place. No diary and no change log. A replaced decision stays in the table, marked as replaced.
4. Set `stale_after` from a known date: the nearest `decide_by`, a deadline the user gave, or 90 days after the oldest rival or fee check. With none of these, leave it out.
5. Check, save, and say what changed.

## Experiments

For "new experiment for", starting one, or "close the experiment": open `references/experiments.md` and follow it.

## What needs me

Run `node <checker>/bin/hq.mjs today` and answer from its output, without opening other files. Say the date of the copy if it gives one.

If it reports an error, say so and what to do. Never answer "nothing" from an error, from empty output or from a script that did not run. Without settings, say you cannot tell.

## If saving is not possible here

No network, no permission, or GitHub refused: leave the work folder where it is, run the check, and end with the exact command for the user, with real paths:

```bash
node <checker>/bin/hq.mjs save <work folder> -m "<message>"
```

## Rules

- A guess is marked "our guess".
- A competitor or a fee has a source and a date.
- Sales and income go only to the numbers folder, never into a plan, a message or a file name.
- Never write a key or password into a file.
- `verified` by `human:owner` is written only after the user says so.
- Another agent's document is a proposal until the user confirms it.
- An answer about the product is never permission to publish, spend, message, delete or merge.
- Never edit a list (`index.md`) by hand.
- Never push or open a pull request in another way than `save`.
