# Three reviews

Open this after the user has answered, when the page is updated and before you save.

Start three fresh agents, one for each prompt. Give each the prompt and the full text of the plan files, and nothing else: no chat, no summary, no opinion of yours. They may search the web for evidence.

If you cannot start agents, do the three yourself, one at a time, reading only the plan, and tell the user they were not independent.

Add these rules to the end of each prompt:

```text
Try to show that this plan fails. Return at most five findings, the worst first.
Each finding has: the problem, the evidence (a line from the plan, or a link with the
date you read it), and what would change your mind. Say "our guess" for anything you
cannot support. Do not praise, do not rewrite the plan, and do not change any file.
If you cannot search the web, say so and name no rival or price from memory.
```

## The buyer

```text
You are the person this plan says will pay. Would you pay? What do you use today
instead? What stops you from trying it, and from coming back?
```

## The rival

```text
You sell something close to this. What exists already, free or cheaper? What here
cannot be copied in a month?
```

## The one-person team

```text
You are one person who must build this alone and keep it true afterwards. Can one
person build this and keep it true? What should be cut?
```

## After the reviews

- Check each finding. Fix in the plan what is clearly right.
- Put what cannot be fixed under Risks, or make it an experiment.
- A finding that would change the promise, who pays or what is built is the user's choice: add it to `waiting_on_owner`, with an `id` that starts with `review-`. Do not decide it yourself.
- Tell the user in a few lines what changed and what was not accepted.
