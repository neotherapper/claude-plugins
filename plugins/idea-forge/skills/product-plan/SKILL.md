---
name: product-plan
description: "Where plans, field guides and research about the user's products are made and kept. Use it for any of these, about an app, a game, a YouTube channel, a new idea, a genre or a category: a plan, a roadmap, a field guide, competitor or market research, a feature comparison, a review analysis, a playtest report, a score or ranking of ideas, personas, user stories, ways to earn, an experiment ('plan this app', 'plan this game', 'make a field guide for', 'research competitors for', 'update the plan for', 'new experiment for', 'close the experiment'). Use it also when another skill or a web search does the finding: this one saves the result where the user finds it again. Use it when the user asks what is next or 'what needs me', leaves the choice of work to you ('improve something'), pastes a line that starts with 'HQ answer:', 'HQ idea:' or 'HQ new idea:', or parks, drops or adds an idea. Not for judging whether an idea is worth building (use evaluate), finding ideas (use generate), or planning a coding task."
license: MIT
metadata:
  version: "0.5.1"
---

# Product Plan

> Paths in this skill are relative to the folder that contains this SKILL.md. Resolve them to absolute paths before reading a file or running a script.

The reader of your pages is one busy person who builds small products alone and wants to earn from them. Write plain words, no jargon and no padding. This skill has its own questions and its own stop: do not load a general brainstorming or planning skill next to it.

## Settings

Read the file named by `$IDEA_FORGE_CONFIG`, or `~/.config/idea-forge/config.yaml`.

```yaml
plans_repo: ~/plans              # repository that holds the plans
plans_copy: ~/plans-copy         # read-only copy that the script keeps
work_home: ~/plans-work          # work folders
numbers_home: ~/plans-numbers    # private figures
checker: ~/plans/tools/hq        # folder of the hq script
save_to: plans-inbox             # main only after the user says so
sources: ~/plans/tools/SOURCES.md   # optional: data sources and scripts, and what not to use
facts_check: node ~/plans/tools/kb/kb.mjs check   # optional: finds each quote on its page
after_save: zsh ~/plans/tools/rebuild.sh   # optional: rebuilds the overview site
```

`<checker>` below is the `checker` value. Run the script as `node <checker>/bin/hq.mjs <command>`.

**Without this file:** never assume the current folder, which may be public.

- If the user named a folder for plans, use it. If not, make a temporary one (`mktemp -d`). Say it can be wiped. Make "Where should plans be kept?" one of your questions.
- Offer to write the settings file. Write it only after a yes.
- Keep no figures. Follow the format by hand: same file paths, checked by eye against `references/plan-format.md`.
- There is nothing to save with. End by giving the folder. If the user names another folder, move the files there.

**The script does not run:** say what failed. Follow the format by hand in a new folder under `work_home`. Say the check did not run.

**`work_home` cannot be written:** ask for write access. If you cannot get it, use a temporary folder, say so and give the folder. See "If saving is not possible here".

## First: the goal

Run `node <checker>/bin/hq.mjs goal` before you plan, research or choose work. It prints the user's goal, the product that is pushed now and what agents may do alone. Act on it:

| The user | You |
|---|---|
| Leaves the choice of work to you | Take the next step of the pushed product. None chosen: say so and ask the user to choose. Never choose for them |
| Brings a new idea, or asks for research on one | Follow "Research on a new idea" in `references/documents.md`: the result is saved, not only told. Do not build. Say in one line that a product is being pushed first, or that none is chosen yet |
| Has an idea scored, or ideas ranked, by any skill | Save the result as in "A score or a ranking of ideas" in `references/documents.md` |
| Asks for a certain piece of work | Do it. At most one line about the goal |

It fails, or there is no goal page: say so in one line and carry on.

## Plan a product

For "plan this app", "plan this game" or "plan my channel".

1. **Look for what exists:** the plans copy (`ideas/index.md`, then that product's folder; if the copy is not there yet, `open` in step 3 makes it), the product's code folder, and documents the user names. Read the newest file first. When two disagree, say so in your reply and do not pick silently. If the product already has a `PLAN.md`, go to "Update a plan".
2. **Look at rivals** for about ten minutes: the three closest, what they do, what they charge, how recent. One of the three is always the simplest or cheapest, often free. Keep a link and date for each. No version numbers on the page. Without web search, write "Closest rival: rivals not checked yet" under "The promise" and never name rivals or prices from memory.
3. **Open a work folder:** `node <checker>/bin/hq.mjs open <slug>`. It prints the folder. The slug is lowercase with hyphens; reuse the product's existing one. If you invented a name for the product, mark it "our guess" on the page; the slug stays. If it returns an unfinished folder with a plan in it, continue from that plan.
4. **Write only `ideas/<slug>/PLAN.md`,** one page. Open `references/plan-format.md`, and `references/app.md`, `references/game.md` or `references/youtube.md` for the kind.
   - `Closest rival:` under "The promise": the rival hardest to beat, usually the simplest or cheapest. Name one thing it does not offer, going by its own page, and this product will, on the platform you plan. "Easier" or "less setup" alone is not a reason. With none, write "No reason yet to choose this" and make finding one the next step.
   - `Could earn by:` under it: what people pay for, a first price (our guess, based on the rivals' prices) and when you ask for it. A rival's price used as that base has its link and date on the page. Without web search, write "our guess, rivals' prices not checked". The roadmap asks for money before the stage that adds more content or features; this does not apply to adverts and payouts. If you ask for money before something is built, the page says to tell people openly that it is not there yet, and to refund them if it does not come. Money with no price (adverts, a platform's payout, affiliate): name instead the first level or rule that unlocks it, with its source and date, or "not checked yet".
   - A new plan has stage `planned`. Use `idea` if the user says they are only considering it, or asked only for research.
   - Fill in what the user did not say and mark it "our guess", rules and targets too.
   - `next`: one person can do it this week, without building if possible, and its result could change the plan. The first roadmap stage names the result of this step that means stop, as a target in the present tense: "if 0 of 20 visitors pay, stop".
   - Decisions has a row for the goal: where the number comes from (the user, or your reason) and which result makes you stop or change. It also says what reaching the goal would earn, from the price and the target, or "earns nothing yet".
   - Put your questions in `waiting_on_owner`, so they are not lost.
5. **Check:** `node <checker>/bin/hq.mjs check <work folder> --partial`. Fix every error in your files. Report an error or warning in a file you did not change; do not edit that file.
6. **Show the page and stop.** Do not paste the header. Write your reply in this order:
   - Plain sentences: the goal and by when, who pays, how it could earn, where it will run (web, Telegram, phone and so on), the next step.
   - Paste the text of the page from the file, unchanged.
   - Any documents that disagree.
   - At most three questions, all at once. Ask only what changes what gets built or earned, or where plans are kept. A theme, a name or a wording is your guess, not a question.

   Then end your turn. Do not research more, write other files or save.
7. **After the answer:**
   - Open the same folder again (`node <checker>/bin/hq.mjs open <slug>`), and put the answers in. Each answered question becomes a row under Decisions and leaves `waiting_on_owner`. Only if they say they checked the page, add `verified: [{by: human:owner, at: "<time>"}]` to `PLAN.md`, never to files they have not seen. Take that time before your first edit: it is when they checked. Take the time for `generated` after your last edit, so the page shows as changed since the check.
   - Research deeper.
   - Run the three reviews in `references/reviews.md`.
   - Write only the other files that a decision needs (see the file for the kind).
   - Check, save, and report in a few lines. If they checked the page, say in one or two lines which sentences are new.

## Save

```bash
node <checker>/bin/hq.mjs save <work folder> -m "docs(plans): add <title> plan"
```

The message holds no figures and no keys. Saving uploads to the branch named in `save_to`.

If the settings have `after_save`, run that command once after the last save, so the overview site shows the change. If it fails, say so in one line; the plan is saved all the same.

| It says | Do |
|---|---|
| Saved, or unchanged | Name the branch. Unless it is `main`, the plan waits there until the user merges it. Pass on the list of uploaded files in one line, and any warnings |
| Errors | Fix your files and save again. For a file you did not change, report it |
| Someone changed this file | `open <slug> --new`, add your changes to the new folder, save that |
| `main` and the waiting branch hold different versions | Tell the user to merge the waiting branch on GitHub first, or delete the waiting branch if it was merged already, then save again. Never merge or delete it yourself |
| Others kept saving | Run the same command again |
| GitHub refused, did not let `hq` in, or could not be reached | See "If saving is not possible here" |
| Anything else, such as a warning from `open`, "not a git repository", "no main branch", "cannot be joined" or "could not finish" | Pass on its words and keep the work folder |

## Update a plan

For "update the plan for".

1. `node <checker>/bin/hq.mjs open <slug>`. An unfinished work folder comes back by itself. Read what is in it first. If it changed a short while ago and not by you, ask the user or take a separate folder with `open <slug> --new`.
2. Was the plan never saved (no `PLAN.md` for this product in the plans copy)?
   - No question is left in `waiting_on_owner` (ids that start with `review-` do not count), and the answers stand under Decisions: run the reviews if they were not done, then carry on.
   - No answers from the user: show the page and its questions again, and stop.
   - Answers: go to step 7 of "Plan a product".
3. Open `references/plan-format.md` before you change any file.
4. Compare the plan with the code, the results and newer documents.
5. Correct it in place. No diary and no change log. A replaced decision stays in the table, marked as replaced. An answered question becomes a row under Decisions and leaves `waiting_on_owner`.
6. Set `generated` after your last edit. A check by the user is dated as in step 7 of "Plan a product". Set `stale_after` from a known date: the nearest `decide_by`, a deadline the user gave, or 90 days after the oldest rival or fee check. With none of these, leave it out.
7. Check, save, and say what changed.

## Guides, rivals and research

For a field guide, a competitor analysis, a feature comparison, a review analysis, a playtest report, or research on a new idea, a genre or a category: open `references/documents.md` and follow it. This also holds when another research skill does the searching: that skill finds, this one decides where the result goes.

## Experiments

For "new experiment for", starting one, or "close the experiment": open `references/experiments.md` and follow it.

## A question about a product

For "what is the next step for X?", "who are X's rivals?" and the like. Change nothing.

Read `ideas/index.md` in the plans copy. Its line gives the stage and the next step: for those, answer from it. For anything else, open that product's `index.md`, then the one file that answers. If the time in the copy's `.hq-copy` file is more than a day old, say that time. Do not search other folders or compare work folders.

If the product is not in the list, look in `ideas/catalogue.yaml` of the plans copy (products without a plan), then run `today` (below): it also names plans that are not saved yet. Without settings, read only the folder the user names, or say you cannot tell.

## What needs me

Run `node <checker>/bin/hq.mjs today` and answer from its output, without opening other files. Say the date of the copy if it gives one.

If it reports an error, say so and what to do. Never answer "nothing" from an error, from empty output or from a script that did not run. Without settings, say you cannot tell.

When the user answers one of the listed questions, continue with "Update a plan" for that product.

## Answers from the overview site, and products without a plan

For lines that start with `HQ answer:`, `HQ idea:` or `HQ new idea:`, for an idea to add, park or drop, and to change a product that has no plan: open `references/product-list.md` and follow it.

## If saving is not possible here

No network, no permission, or GitHub refused: leave the work folder where it is, run the check, and end with the exact command for the user, with real paths:

```bash
node <checker>/bin/hq.mjs save <work folder> -m "<message>"
```

A folder that `open` did not make cannot be saved. Give the folder. Later, run `open <slug>`, copy your files into the folder it prints, then save. If a file is already there, compare the two first.

## Rules

- A guess is marked "our guess".
- Every change of content sets `generated`. A page changed after the user's check must not look checked: `generated` is then later than `verified`.
- A competitor or a fee has a source and a date.
- Sales and income go only to the numbers folder, never into a plan, a message or a file name.
- Never write a key or password into a file.
- `verified` by `human:owner` is written only after the user says so.
- Another agent's document is a proposal until the user confirms it.
- An answer about the product is never permission to publish, spend, message, delete or merge.
- Never edit a list (`index.md`) by hand.
- Never push or open a pull request in another way than `save`.
