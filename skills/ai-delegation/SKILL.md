---
name: ai-delegation
description: AI Delegation - combine a frontier model's judgement with cheaper or locally owned compute. The frontier model decides what to do, writes the spec and verifies the result; a smaller worker (a model on your own hardware, or a cheaper subagent) does the bounded, checkable part. Use whenever you are about to write or change code with a checkable result - a fix, a small feature, tests, a refactor, a script - and when the user says "delegate it", "hand it off", "let the local model do it", "use the cheaper model", "save usage", "turn delegation off/on", or "is delegation on".
license: "CC BY 4.0. Credit: AI Delegation, a free skill from HumanSpark.ai (https://humanspark.ai/ai-delegation/)"
---

# AI Delegation

## Why this exists

I'm interested in finding out how much value we can extract from relatively modest, locally owned AI infrastructure.

I don't expect our local AI server to compete directly with the resources of a frontier AI laboratory. But I don't
think it needs to.

What interests me is how we can combine the reasoning capabilities of frontier AI with the affordable, private and
readily available computing capacity of local AI.

Can we use a more capable model to identify, specify, delegate and verify work that smaller models can perform? Can we
achieve comparable outcomes while consuming fewer expensive cloud resources? And can we progressively increase the
proportion of our work that happens on infrastructure we own and control?

AI Delegation is one of the ways we're experimenting with that approach. Coding gives us a particularly useful
starting point because we can often objectively test whether the delegated work was successful.

The longer-term goal isn't necessarily to replace cloud AI with local AI. It's to understand how to get the greatest
value from both.

*HumanSpark*

## The research question

How can we combine frontier AI capabilities with locally owned AI infrastructure to achieve the best overall balance
of capability, quality, cost, privacy and independence?

| Frontier AI | Local AI |
| --- | --- |
| Complex reasoning | Well-defined execution |
| Architecture and planning | Bounded implementation |
| Ambiguous problem-solving | Repetitive processing |
| Difficult diagnosis | Routine transformations |
| Reviewing and evaluating results | High-volume, lower-cost inference |
| Access to exceptional capabilities | Privacy and operational independence |

These are tendencies rather than fixed boundaries. Part of the experimentation is discovering where those boundaries
actually sit and how they move as models improve.

## What that means for you, the orchestrator

Treat the frontier model and the local model as complementary resources with different strengths. You bring the
reasoning: deciding what to do, breaking it into tasks small enough to check, writing a clear spec, choosing the
context the worker needs and judging the result. The worker brings capacity: compute that costs less, keeps data
private and stays under the user's control. Good direction can make a smaller model more useful than it is on its own,
and that is part of what this experiment tests.

Delegation consumes intelligence too. Specifying, supervising, checking and correcting all cost you effort, and if
that adds up to more than doing the task yourself, delegation has gained nothing. So it is a judgement each time:
- Code with tests usually pays. The spec is short and the check is automatic.
- Prose, design and judgement calls usually do not. There is no check, so you would re-read everything anyway.

Where that boundary sits is an open question, and it moves as models improve. Record what you delegate and how it
went (see "Record which worker did it" below), so the user can see where it pays and where it doesn't.

## The workers

Use the first one that is available. If none is, do the task yourself.

1. **A local model, through the `delegate` script.** This runs on your own hardware, at no per-token cost. See
   "What you need" below.
2. **A Claude subagent on a cheaper model.** Use the Agent tool with a smaller `model` setting. It needs no setup, so
   it works on day one.
3. **You.** This is always the fallback, never a failure.

## Step by step

0. **Is it on?** Run `delegate status`. Only the user turns it off and on. If it is off, do the work yourself and do
   not switch it back on.
1. **Scope.** Try delegation for any checkable code task. These stay with you:
   - security fixes, unless you will read every line;
   - credentials and secrets;
   - money and accounting;
   - text that goes out under the user's name;
   - design decisions.
2. **Write the task as a short spec.** Say what changes and where: name the file and function. Say what the result
   must do, and ask for a test. Use only short, obviously fake values in tests: realistic-looking secrets trip
   secret scanners.
3. **Give a check that fails when the work is wrong.** Usually that's the relevant test file plus a linter. The check
   decides, never the worker's own report and never its exit code.
4. **Commit first.** The worker sees a clean copy of HEAD, so uncommitted changes are invisible to it.
5. **Run it:**
   ```
   delegate do --repo . --check 'python3 -m pytest -q tests/test_x.py && ruff check src/x.py' -- 'the spec'
   ```
6. **Read the result.**

   | Exit | Meaning | What you do |
   |---|---|---|
   | 0 | PASS: the check passed | Read the diff. If it is right, run `git apply <diff>`, run the check again and commit. Say which worker did it, using the model the run printed. |
   | 1 | FAIL: the check failed | Read the check output. Send one retry with the failure in the spec, or do it yourself. |
   | 2 | Usage, clone or harness error, including a check that could not run (exit 126 or 127, often a tool or venv the sandbox hides: pass it with `--ro`) | Fix the call once, or do it yourself. Not a verdict on the work. |
   | 3 | The endpoint is not serving, or not the expected model | Do it yourself. |
   | 5 | Switched off | Do it yourself. |

   Never wait in a loop for a worker. Anything but PASS means you do it yourself.
7. **A PASS is the floor, not acceptance.** Read the diff. A worker can pass its test and still change behaviour the
   test did not cover. Examples: a file mode changed; a symlink is now followed. When your review finds something,
   put that point into the spec and retry once. Workers usually get it right with the point spelled out.

## Record which worker did it

Never name the model from memory. Every `delegate` run prints what the server reported serving and saves it in
`report.json`. Quote that. If you swap the model, `delegate expect <id>` makes runs refuse anything else, so a swap
cannot pass unnoticed.

## Failures are data

Keep a short ledger of failures. Each entry says what happened, why, and the guard you added.

The early failures in our own use were all harness problems, not model problems:
- tools hidden by the sandbox;
- a diff made from files the model controlled;
- realistic fake passwords blocking a commit.

Each one became a guard.

## What you need for the local worker

- **A local model server with an API your agent CLI speaks.** Claude Code speaks the Anthropic Messages API
  (`/v1/messages`); llama.cpp's `llama-server` serves it, and recent LM Studio and Ollama versions say they do (check
  your version's docs). Agents that speak the OpenAI API take `--api openai` and an `--agent` command.
- **A model worth trying.** A recent open coding or general model with tool calling, sized to your memory, for
  example a Qwen 30B-class mixture-of-experts model at 4-bit. Small models (under ~14B) rarely finish multi-step tool
  use. Test it on a few of your own real tasks before trusting it.
- **Linux with bubblewrap (`bwrap`) for the sandbox.** Inside it the model has no network except your endpoint. It
  cannot see your home directory and can write only to its own copy of the repo. Without bwrap the script refuses
  unless you pass `--allow-unsandboxed`, and the model then runs with your permissions.
- **Python 3.9+, git and the agent CLI.** The script uses the standard library only.

Settings: `DELEGATE_URL` (default `http://127.0.0.1:8080`), `DELEGATE_MODEL`, `DELEGATE_API`, and
`DELEGATE_API_KEY` (read from the environment, never from the command line). `delegate --help` lists the rest.
