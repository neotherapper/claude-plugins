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

**Without this file:** never assume the current folder, which may be public.

- If the user named a folder for plans, use it. If not, make a temporary one (`mktemp -d`). Say it can be wiped. Make "Where should plans be kept?" one of your questions.
- Offer to write the settings file. Write it only after a yes.
- Keep no figures. Follow the format by hand: same file paths, checked by eye against `references/plan-format.md`.
- There is nothing to save with. End by giving the folder. If the user names another folder, move the files there.

**The script does not run:** say what failed. Follow the format by hand in a new folder under `work_home`. Say the check did not run.

**`work_home` cannot be written:** ask for write access. If you cannot get it, use a temporary folder, say so and give the folder. See "If saving is not possible here".

## Plan a product

For "plan this app", "plan this game" or "plan my channel".

1. **Look for what exists:** the plans copy (`ideas/index.md`, then that product's folder; if the copy is not there yet, `open` in step 3 makes it), the product's code folder, and documents the user names. Read the newest file first. When two disagree, say so in your reply and do not pick silently. If the product already has a `PLAN.md`, go to "Update a plan".
2. **Look at rivals** for about ten minutes: the three closest, what they do, what they charge, how recent. Keep a link and date for each. Without web search, write "Closest rival: rivals not checked yet" under "The promise" and never name rivals or prices from memory.
3. **Open a work folder:** `node <checker>/bin/hq.mjs open <slug>`. It prints the folder. The slug is lowercase with hyphens; reuse the product's existing one. If you invented a name for the product, mark it "our guess" on the page; the slug stays. If it returns an unfinished folder with a plan in it, continue from that plan.
4. **Write only `ideas/<slug>/PLAN.md`,** one page. Open `references/plan-format.md`, and `references/app.md`, `references/game.md` or `references/youtube.md` for the kind.
   - Under "The promise", a `Closest rival:` line says why someone would still choose this.
   - Under it, a `Could earn by:` line gives the best way to earn and why, marked "our guess" if it has no source.
   - A new plan has stage `planned`. Use `idea` only if the user says they are only considering it.
   - Fill in what the user did not say and mark it "our guess".
   - `next` is one step that can be done this week.
   - Put your questions in `waiting_on_owner`, so they are not lost.
5. **Check:** `node <checker>/bin/hq.mjs check <work folder> --partial`. Fix every error.
6. **Show the page and stop.** Do not paste the header. Write your reply in this order:
   - Plain sentences: the goal and by when, who pays, how it could earn, where it will run (web, Telegram, phone and so on), the next step.
   - The text of the page.
   - Any documents that disagree.
   - At most three questions, all at once. Ask only what would change the plan.

   Then end your turn. Do not research more, write other files or save.
7. **After the answer:**
   - Open the same folder again (`node <checker>/bin/hq.mjs open <slug>`), and put the answers in. Each answered question becomes a row under Decisions and leaves `waiting_on_owner`. Set `generated`. Only if they say they checked the page, add `verified: [{by: human:owner, at: "<now>"}]` to `PLAN.md`, never to files they have not seen.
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
| Saved, or unchanged | Name the branch. Unless it is `main`, the plan waits there until the user merges it. Pass on any warnings |
| Errors | Fix the named file, save again |
| Someone changed this file | `open <slug> --new`, add your changes to the new folder, save that. If it conflicts again, see below |
| Others kept saving | Run the same command again |
| GitHub refused, or could not be reached | See "If saving is not possible here" |

A second conflict after `open <slug> --new`: tell the user that the waiting branch and `main` disagree, and that merging the waiting branch solves it. Do not merge it yourself.

## Update a plan

For "update the plan for".

1. `node <checker>/bin/hq.mjs open <slug>`. An unfinished work folder comes back by itself. Read what is in it first.
2. Was the plan never saved (no `PLAN.md` for this product in the plans copy)?
   - No answers from the user: show the page and its questions again, and stop.
   - Answers: go to step 7 of "Plan a product".
   - Answers already under Decisions: only the save is missing, so carry on.
3. Open `references/plan-format.md` before you change any file.
4. Compare the plan with the code, the results and newer documents.
5. Correct it in place. No diary and no change log. A replaced decision stays in the table, marked as replaced.
6. An answered question becomes a row under Decisions and leaves `waiting_on_owner`.
7. Set `generated`. Set `stale_after` from a known date: the nearest `decide_by`, a deadline the user gave, or 90 days after the oldest rival or fee check. With none of these, leave it out.
8. Check, save, and say what changed.

## Experiments

For "new experiment for", starting one, or "close the experiment": open `references/experiments.md` and follow it.

## What needs me

Run `node <checker>/bin/hq.mjs today` and answer from its output, without opening other files. Say the date of the copy if it gives one.

If it reports an error, say so and what to do. Never answer "nothing" from an error, from empty output or from a script that did not run. Without settings, say you cannot tell.

When the user answers one of the listed questions, continue with "Update a plan" for that product.

## If saving is not possible here

No network, no permission, or GitHub refused: leave the work folder where it is, run the check, and end with the exact command for the user, with real paths:

```bash
node <checker>/bin/hq.mjs save <work folder> -m "<message>"
```

A folder that `open` did not make cannot be saved. Give the folder. Later, run `open <slug>`, copy your files into the folder it prints, then save. If a file is already there, compare the two first.

## Rules

- A guess is marked "our guess".
- Every change of content sets `generated`. A page changed after the user's check must not look checked.
- A competitor or a fee has a source and a date.
- Sales and income go only to the numbers folder, never into a plan, a message or a file name.
- Never write a key or password into a file.
- `verified` by `human:owner` is written only after the user says so.
- Another agent's document is a proposal until the user confirms it.
- An answer about the product is never permission to publish, spend, message, delete or merge.
- Never edit a list (`index.md`) by hand.
- Never push or open a pull request in another way than `save`.
