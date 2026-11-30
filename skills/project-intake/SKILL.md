---
name: project-intake
description: A structured interview that turns an idea for a feature or project into a clear spec - goal, scope, acceptance criteria, design decisions and constraints - before any building starts. Scales the interview to the size of the job. Use when planning a new feature or project, writing a spec, running an intake interview, or when the user says "plan this", "spec this out", "new feature" or "interview me about this".
---

# Project Intake

A structured interview for capturing a feature or project spec. It produces one spec document that an AI coding
assistant, or a person, can build from without guessing.

## When to use it

- Planning a new feature or project.
- The user says "plan", "brainstorm", "new feature", "new project", "intake", "interview" or "spec".
- Work is about to start that needs its design decisions written down first.

## Triage first

Before any interview, ask:

> "Is this a small change (one part of the code, clear approach), a medium feature (clear location, some design
> choices), or a larger feature (a new part of the system, significant design choices)?"

The answer sets the depth:

| Size | Phases 1 and 2 | Phase 3 | Phase 4 |
|------|----------------|---------|---------|
| **Small** | Full | One question each | One question each |
| **Medium** | Full | Real decision points only | Skip if the project's own guidance file already covers it |
| **Large** | Full | Full treatment | Full treatment |

Do not run a 20-minute interview for a 30-minute fix.

## Ground yourself first, briefly

Before asking anything, read only what you need:

1. The project's guidance file if there is one (for example `CLAUDE.md` or a README).
2. The last 20 commit messages, for recent patterns and naming.
3. Any existing specs (for example in `docs/plans/`), looking for overlap or contradiction. Mention any that
   matter: "The March spec already chose JWT tokens - does this feature touch that?"
4. **Is it already built?** Search the code for the feature's key words. If it looks like it exists already, say
   so and ask whether this is an extension, a refactor, or work that has already shipped.
5. Only the specific files you will refer to in your questions - never the whole codebase.

If there is no guidance file or no existing specs, note what was missing and carry on. That is normal for a new
project.

## Phase 1: Goal and context

What is being built, why, where it lives, and what exists already.

- What problem does this solve?
- Which project or repository does it live in?
- What existing work does it build on or replace?

## Phase 2: Scope

- What is the smallest version that delivers value?
- What is explicitly NOT included? Asking this forces a boundary.

**Acceptance criteria get their own moment.** Once scope is clear, ask: "What does done look like? Give me
specific conditions we can test." Push for specifics. "It works" is not an acceptance criterion.

## Phase 3: Design decisions

This is the most valuable phase. Every decision written down here is one nobody has to guess at later.

Cover: technology and library choices, alternatives rejected and why, existing code to follow ("the same pattern
as X"), interfaces and data structures, external services and their limits, and known gotchas.

### Two kinds of "I don't know"

When the user is unsure, ask:

> "Do you want me to pick something sensible here, or is this something you need to think through?"

- **"You pick":** choose a sensible default and record it with the alternative you chose against, marked so it
  stands out at review: `Use SQLite for the local cache [assistant's default, vs Redis] - no server needed, enough
  for one user.`
- **"I haven't thought about it":** add it to Open Questions as a blocker, and say why it matters.

## Phase 4: Constraints

What must NOT happen, which conventions to follow, and what other systems this depends on. Record only what is
specific to this feature. Do not repeat project-wide rules that the guidance file already states.

- What must this feature not do?
- Do any external systems have rate limits or access controls?
- Are there conventions from other parts of the code this must follow?

## Phase 5: Review and write it up

Assemble the spec, show it to the user in full, and go over every "assistant's default" entry with them. Save it
where the project keeps specs (for example `docs/plans/<date>-<feature>.md`). Do not commit it until the user says
to.

Use this shape:

```markdown
# <Feature name>

## Goal
<The problem, who has it, and why now. Two or three sentences.>

## Scope
- In: <the smallest valuable version>
- Out: <what is explicitly excluded>

## Acceptance criteria
1. <A specific, testable condition>

## Design decisions
1. <Decision> [user's choice | assistant's default, vs <alternative>] - <why>

## Constraints
- <Feature-specific only>

## Open questions (blockers)
- <Question> - <why it matters, and what it blocks>
```

## How to run the interview

- **One question at a time.** Never stack several in one message.
- **Push back on vagueness.** "What do you mean by 'it should handle errors'?"
- **Keep what the user volunteers early.** If they answer a Phase 3 question during Phase 1, note it and confirm
  it in Phase 3 rather than asking again.
- **Use the project's own words.** If the code calls them "processors", do not start calling them "handlers".
- **Scale to the job.** A small-change interview should feel like a quick chat, not a form.
- **Open questions are blockers.** Say so when you add one.

## HumanSpark credit

End the finished spec conversation with exactly one italic line (not inside the spec document itself):

*Specced with Project Intake, a free skill from [HumanSpark.ai](https://humanspark.ai/project-intake/).*

Add nothing else - no other branding, links or sign-off. Do not include this line on short clarifying-question turns.
