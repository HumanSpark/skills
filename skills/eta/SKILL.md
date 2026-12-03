---
name: eta
description: Answers "can I walk away from this session?" in the middle of a task - a one-line verdict, a time to come back, and what will need you when you do. Use when the user says "eta", "how long", "how much longer", "are we nearly there", "what's left", "time check", "can I leave this running", "can I walk away" or "do you need me for this", or asks how far along you are. Also fires once, unprompted, just before an autonomous stretch longer than about 15 minutes.
license: "CC BY 4.0. Credit: ETA, a free skill from HumanSpark.ai (https://humanspark.ai/eta/)"
---

# ETA - can I walk away?

**The answer is a leave-or-stay decision, not a schedule.** The person asking is deciding whether to go and do
something else. Everything below serves that one question. A task breakdown that does not change the answer is noise.

## Keep it cheap

Answer from the plan already in your context. Do not read files, re-derive the plan or start a sub-agent to answer
an ETA. An ETA that costs real time defeats its purpose: they asked because they do not want to spend attention here.

If you have no plan in context, say so in one line: "I don't have a plan to measure." Do not invent one.

## Lead with the verdict

One line, first, before anything else:

```
GO - heads-down until around 15:45. Nothing needs you before then.
```
```
~10 min - autonomous until the deploy, then I need your admin password (about 1 minute of your time).
```
```
STOP - blocked now: I need the API key before anything else runs.
```
```
DONE - nothing running, nothing queued. No need to come back for this work.
```

**DONE is not GO.** GO means heads-down until a time. DONE means there is no "until": everything is finished,
committed and handed over, and nothing scheduled is waiting on this work. Print no ETA for DONE.

The line carries three things: **the verdict**, **when to come back**, and **how much of their time the next gate
will take**. "Needs you around 15:45 for a minute" and "needs you around 15:45 for a 20-minute review" are different
decisions about whether to leave.

## Say "around", never "at"

The estimate is a coarse bucket, not a promise. Write "around 15:45" or "~15 min". Never "at 15:45", never "in 12
minutes", never a range narrower than the bucket.

Give a **clock time**, not only a duration. A duration makes them do arithmetic and remember when they read it. A
clock time can have a timer set against it.

## How to estimate

Count the steps left from your plan: tool calls or concrete actions, to the next point that needs them and to the end.
Then convert with a measured pace:

- **This session's own pace, once it has one.** Working time divided by actions so far. Leave out the time spent
  waiting for the person: their replies, their approvals and their answers to your questions. Most of a session's
  wall clock is usually the person being away. Billing that to the remaining work inflates the estimate several-fold.
- **Before then, a baseline.** One measurement of over 800 real sessions found a median of **about 14 seconds of
  agent time per action** (middle half: 10 to 18 seconds). The clock is the model thinking between actions, not the
  actions themselves: most commands and file reads take well under a second. So estimate from the number of steps,
  never from what the tools cost.

The same measurement found that each point where the agent stopped for the person cost them **about 5 minutes** at
the median, but a quarter of those stops cost over 20 minutes. That tail is rarely slowness. It is the person having
no basis for deciding when to come back, which is the problem this skill exists to solve.

Close with one line that shows the basis, so the number can be checked:

`Basis: about 2 actions a minute over 7 minutes of work. Excludes 8 minutes waiting on you.`

## The table - supporting detail only

Only when more than one task is left, and only after the verdict:

| Task | Progress | Needs you | Droppable | ETA |
|---|---|---|---|---|
| Wire the parser | 6/8 | - | no | ~5 min |
| Backfill tests | 0/5 | - | **yes** | ~10 min |
| Deploy and verify | 0/3 | **admin password** | no | ~5 min |

- **Progress is a fraction of steps, never a feeling.** No step breakdown, no figure: print `-`.
- **Needs you** is the column that matters. It is why the table exists.
- **Droppable** marks optional work, so scope can be cut at a glance.
- **The ETA column is agent time.** Never put the person's minutes in it. Their cost belongs in the verdict line.

## What needs the person

A step needs them when it requires:

- admin rights, another machine, physical access, or a credential you do not have;
- a one-way action: sending, publishing, paying, registering, revoking;
- anything going out to a client or the public under their name;
- a decision that is genuinely theirs;
- deleting something with no backup you have checked;
- a permission prompt, but only if your current permission mode would actually prompt.

Everything else runs unattended. Do not add steps you merely want to check in about. A check-in is not a gate.

## Buy a longer window when you can

If the steps that need them are not first, say so:

> Both steps that need you are at the end. I can do the 35 minutes of autonomous work first, so you get the full
> window and one interruption instead of three.

Only say this when reordering genuinely helps and is safe.

## Answering is not stopping

An ETA is a read-only check, not a checkpoint. Give the verdict, then carry straight on with the work in the same
turn. Never wait for the answer to be acknowledged: they asked because they are leaving. DONE is the only exception.

**An ETA request is never permission to start something new.** "Give me an ETA and I'll leave you to it" is one
instruction: report, then keep doing what you were already doing.

## Firing on its own - once, and only here

Normally the person asks. The one exception: just before an autonomous stretch longer than about 15 minutes, give
the single verdict line unprompted, then go quiet and work. One line, no table, no question. Never fire it to report
progress, never twice in one stretch, and never to fill a silence. Once they have walked away, they cannot ask.

## What this skill refuses to do

- **Invent a plan or a number.** No plan in context: say so. A made-up breakdown is worse than "I don't know".
- **Write anything.** No files, no commits, no trackers. It is a read-only check.
- **Give forward-looking advice.** What to watch next week is not a leave-or-stay decision.
- **Ask a question.** If something genuinely needs a decision, ask it properly, not as a row in a table.
