# Money and ways to earn

Open this when you worked on a way to be paid, when a place that pays approved, refused or closed something, when you read an amount, or for a line that starts with `HQ way:`.

A **way** is one product at one place that pays, in one currency. It has an entry when an account exists, was refused, or waits for a step. An idea for earning stands in the plan, not here. The entries and the amounts are in the numbers folder on the user's computer, outside every repository. Never copy an amount into a plan, a commit, a message or a prompt for another agent.

## After you worked on a way

```bash
node <checker>/bin/hq.mjs money <product>
node <checker>/bin/hq.mjs money add <id> product=<slug> by=tips place="<who pays>" state=ready turn=owner next="Open the account" checked=<today> source="<page with the rules>"
node <checker>/bin/hq.mjs money set <id> state=open turn=nobody started=<today> unit=USD
```

| State | Use it when |
|---|---|
| `open` | It can earn now. Try it yourself first, up to the point where money would move |
| `ready` | Built, and one step opens it: an account, an upload, a switch |
| `gate` | Closed until a number is reached. Write it in `gate`, with the place's own words in `needs` |
| `waiting` | Somebody else must approve |
| `not built` | It was decided, and we must build something first |
| `not possible` | The place's rule leaves the user out. Say which in `needs` |
| `closed` | It was open and is not any more. Say why in `needs`, and take its links or buttons out of the product |

- `turn` is who does `next`: `owner`, `agents` or `nobody`. An account, terms, a price, a payout method and a test purchase are always the owner's. `next` is one sentence that they can do without asking you back.
- Read the rules on the place's own page and give its address in `source` and the day in `checked`. When a rule changes on a known day, set `look_again` to it.
- `pays_from` is the smallest payout as a number in the way's `unit`, `pays_out` says when it pays ("30 days after the month ends").
- `read` says in words how the number is read today, with the range to choose ("Reports, from the first day to today").

## When you read an amount

```bash
node <checker>/bin/hq.mjs results add <way> money <total> --source "<where you read it>"
```

- `money` is the **total since the way started**, not a month. When the place shows only a period, add `--plus --from <day> --to <day>`: the command adds it to the last total.
- `payments` is how many payments strangers made, also since the start. A test by the owner is not counted.
- `balance` is what the place holds for the user on that day. `received` is what arrived with the user, with `--unit`.
- A lower total than the last one is refused. Is it a refund or a final figure, say so with `--lower "<why>"`. Is it a month, use `--plus`.
- Numbers for a gate go in the same way: `results add <way> subscribers <count> --from <day> --to <day> --source "..."`.
- An estimate is an amount too. When the final figure comes, write it with the same last day.
- You could not read it: write nothing. "Not known" is right, 0 is not.

**When the product can count it itself**, let it report. `results read` asks the product once a day and writes payments, money, use and return, so nobody types them. What the product must answer is in `<checker>/FORMATS.md`, under "Reports". It needs a private address in the product and a settings file in the numbers folder. Build it on a branch. Putting it live and adding its secret to the keychain are the user's. Until then, and for every place without a report, write the number by hand as above. The command says when a total by hand is needed first.

**Visits of all sites** come the same way, with one read-only key: `results read visits`. When the numbers folder has no `visits.yaml`, read them by hand. What to put in it is in `FORMATS.md`, under "Visits".

Read a signed-in page only when the user asked for that number or that place. Never put a token, a password or an address that holds one into an entry.

## Lines from the overview site

| Line | Do |
|---|---|
| `HQ way: <id> = Done` | The user says the step in `next` is done. Look at the place's public page or the product to see it. Then `money set` with the new state and the next step, and do what is now the agents' turn as far as the rules let you. You cannot see it: ask one question |
| `HQ way: <id> = Not now` | `money set <id> not_before=<a month from today>` and leave the state. HQ leaves the step out until that day, and so do you |
| `HQ way: <id> = <other words>` | They change the step or answer a question about it. Put it into `next`, or into the plan when it is a decision about the product |
