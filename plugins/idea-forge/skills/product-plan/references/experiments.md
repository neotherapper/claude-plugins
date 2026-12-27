# Experiments and assumptions

Open this for "new experiment for", "close the experiment", and before you write any experiment file.

An experiment is one small file: `experiments/<slug>--<short-name>.md`. The file name is its ID, so it never changes. `<slug>` is the product, or `all-sites`, `games` or `youtube`. An assumption is the same file before a test starts.

## Where to work

Work in a work folder: `node <checker>/bin/hq.mjs open <slug>` (`<checker>` and the settings are explained in SKILL.md; `<slug>` may be `all-sites`, `games` or `youtube`). Read what is in the folder first; if it changed a short while ago and not by you, ask the user or take a separate folder with `open <slug> --new`. If the product's draft was never answered, first do step 2 of "Update a plan" in SKILL.md. After any change, run `node <checker>/bin/hq.mjs check <work folder> --partial`, then save as SKILL.md says. Without settings or the script, follow SKILL.md "Settings".

## The seven states

| `state` | Means |
|---|---|
| `assumption` | Believed, not tested yet |
| `running` | Started; the rules are locked |
| `worked` | `pass_if` was met |
| `did-not-work` | `stop_if` was met |
| `unclear` | Neither rule was met, or fewer people than the rule names |
| `stopped` | Ended before there was an answer |
| `seen` | Measured without a test set first. Never write a rule for it afterwards |

## Fields

Required: `type: Experiment`, `title`, `description`, `product`, `state`, `risk` (`high`, `medium`, `low`: what breaks if this is wrong).

Also: `playbook` (the channel it teaches us about, or `none`), `measure`, `pass_if`, `stop_if`, `decide_by`, `started`, `locked`, `result`, `decision`.

The states `running`, `worked`, `did-not-work` and `unclear` need `measure`, `pass_if`, `stop_if`, `decide_by`, `started` and `locked`. The states `worked`, `did-not-work`, `unclear` and `seen` need `result`.

The text has three sections, empty until there is something to say: `## What happened`, `## Likely reason`, `## What we do next`.

## Writing the two rules

- Write them before the test starts.
- `pass_if` and `stop_if` each give a count of a total: "8 or more of 20 bakers use it twice", "3 or fewer of 20 use it twice".
- Choose counts that a single person can reach by `decide_by`. Counts between the two rules mean `unclear`.
- Ask: would the user really stop at `stop_if`? If not, rewrite it.

## New

`experiments/bread-timer--come-back.md`

```markdown
---
type: Experiment
title: Weekend bakers come back a second time
description: "Give five bakers a paper version before building."
product: bread-timer
state: assumption
risk: high
playbook: none
measure: "bakers who use it on two weekends"
pass_if: "3 or more of 5 bakers use it on two weekends"
stop_if: "1 or none of 5 bakers uses it twice"
decide_by: "2027-02-14"
---

## What happened

## Likely reason

## What we do next
```

Save it as `assumption`. Never write `started` or `locked` by hand, not even to make a check pass.

## Start

Start only when the user says the test begins now. Then run:

```bash
node <checker>/bin/hq.mjs lock <work folder>/experiments/<slug>--<short-name>.md
```

It sets `state: running`, `started` and `locked`. It refuses when a rule is missing or the experiment has already started. After that, never change `measure`, `pass_if`, `stop_if`, `decide_by` or `started`: the check fails. To change a rule, close this experiment as `stopped` and write a new one.

Without the script, leave the state `assumption` and tell the user the rules are not locked.

## Close

Never locked: close it as `seen` and say so. `seen` needs a `result`; if nothing was measured, use `stopped`.

1. Collect what happened. Write the three sections. In a paid test, "What happened" holds no counts at all: "2 of 40 visitors paid" is a sales figure.
2. Propose a state from the rules as written, the likely reason, and what to do next.
3. Show this to the user, ask what they decide, and stop.
4. After the answer, set `state`, `result` and `decision` (what the user chose). A failed test can still lead to another try.
5. If `playbook` names a channel, write the change to that channel's page as text in your message. Do not make it: `save` takes only the product's own files.
6. Run the check and save.

## Results

A result is a count of a total with a date: `result: {count: 3, of: 12, at: "2027-02-14"}`. Say "3 of 12", never only "25%", and never "proven".

0 of n does not mean never. From about 30 people on, a rough rule is that it still allows about 3 in n: 0 of 30 allows about 1 in 10. With fewer people, say only "too few to tell". The written rule still decides the state.

**Sales and money are private.** When the count is of buyers, payments, sales or income, write `result: private` in the file. Put the figure only in the numbers folder, in `<slug>.yaml`, under the experiment's short name:

```yaml
experiments:
  <short-name>: {count: 0, of: 0, at: "2027-02-14", source: typed by hand}
```

Add to the file if it exists; do not replace it. With no numbers folder, write the figure nowhere and tell the user it was not kept. The state word (`worked`) stays in the plan. No plan or experiment text says how many bought or how much came in. In a paid test the file holds no counts, not even of visitors. The counts go only to the numbers folder. A target such as `pass_if: "4 or more strangers pay"` is allowed.
