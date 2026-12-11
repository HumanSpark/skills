---
name: operator-handover
description: Decides whether a command should be handed to a human at all, and packages the ones that must be. First rule - if you can run it yourself, run it; hand over only what you genuinely cannot (sudo, a credential you lack, another machine, physical access, a human judgement). An irreversible action you can perform is a permission request, not a handover. For what survives that gate - absolute paths always, host and account named, one command per block, one idempotent script with phase subcommands instead of paste-blocks, run from a private copy the operator controls (never a fixed name in /tmp), tested as the account that will run it. Use whenever you are about to write a command for someone else to run, even one.
license: "CC BY 4.0. Credit: Operator Handover, a free skill from HumanSpark.ai (https://humanspark.ai/operator-handover/)"
---

# Operator Handover

When a human (the operator) has to run something for you - provisioning, a cutover, a migration,
a recovery, a single `sudo` line - the way you hand it over decides whether it works on their first
attempt. Every rule below exists because a handover failed in the operator's terminal while the
author's own run had passed.

## Rule -1: can you run it yourself? Then run it - there is no handover

Before any packaging, answer one question: **can I run this myself?** If yes, run it and report the
result. A perfectly packaged handover that should not exist fails at a level no formatting rule
can reach.

"The operator has to do this" is three different situations, and only the first is a handover:

| Situation | Correct output | Not |
|---|---|---|
| You genuinely **cannot** - sudo, a credential you do not hold, a machine you cannot reach, physical access | A handover. This skill. | - |
| You **can, but must not without authorisation** - irreversible, external, publishes, sends, charges, deletes | **Ask**: "may I run X?" | A runbook. Handing over the command turns a permission request into an instruction and moves the decision onto them. |
| It needs a **human artefact or judgement** - a recording, a signature, an ear, an eye, a decision | Name the artefact or the question, then offer to do everything downstream of the answer | A command. There is no command for "listen to this". |

**The trigger is capability, not volume.** A long sequence is not a reason to hand it over. The
more commands a task needs, the more valuable it is for you to run them.

**Check the list line by line before handing it over.** Any line you have already run this session
is proof you can run it, and it must not appear in a handover.

## Rule 0: absolute paths, always - including one-liners

Every path in anything handed over is absolute. Never a tilde path, never `$HOME`, never a relative path,
never anything that depends on the operator's current directory. This binds the invocation, every
path inside the script it runs, and every redirect.

The reason is structural: the account that runs `sudo` is usually not the account whose files the
command is about. `sudo` keeps the operator's own home, so `~` resolves to the wrong place:

```bash
sudo python3 $HOME/project/tools/thing.py      # the operator's home: does not exist there
sudo python3 /srv/app/project/tools/thing.py    # correct: the service account's real path
```

A redirect in a `sudo` line is performed by the operator's shell, too: `> $HOME/report.md` writes into
their home, and a redirect into a service account's repository leaves root-owned files that account
can no longer rewrite. Send output to a path both can reach, or have the script write it and fix
ownership.

**Never a `<placeholder>` in a line meant to be pasted.** Angle brackets are shell redirects.
`<unit>` is read as "take input from a file called unit", and the line dies with a syntax error.
A synopsis may use `<unit>`; a line meant to be copied names a real value and says "substitute
yours".

**Render the command and run it** from an unrelated directory (`cd /`) before handing it over. Not
read it - run it. If it needs root, run the parts that do not: the parsing and the path resolution
are what break, and both fail without privilege. If the command comes from a tool's own usage text,
copy it from that output, not from the source - variables and `$0` sit in between.

**You cannot verify a command only the operator can run.** Report it as unverified until they paste
back what happened. Never reason forward from what it "would have" done.

## Rule 0a: the operator's shell may not be bash

Many operators use fish or zsh interactively. `$?`, `VAR=x cmd`, `[[ ]]`, heredocs and some
expansions either fail or mean something else. Fish refuses `$?` outright, which costs a full
round-trip for a diagnostic that was meant to save one.

**Wrap anything with shell syntax in `bash -c '...'`.** It works when pasted into any shell, and the
single quotes keep `$?` and `$(...)` intact:

```bash
bash -c 'ssh -o ConnectTimeout=8 buildhost true; echo "exit=$?"'
```

A bare command with only arguments needs no wrapper. The trigger is shell syntax - exit codes,
variables, chaining, redirection, loops - not length. Do not translate into the operator's dialect
instead: two dialects of one instruction is how a command gets pasted into the wrong shell.

## Rule 0b: name the host and the account - in the prose, never inside the block

On a fleet where several machines carry the same paths, an absolute path is host-ambiguous: being
correct is exactly what lets a wrong-machine run succeed silently. The same holds for accounts on one
machine - file ownership, credentials and `systemctl --user` scope all depend on who runs it.

**Say which machine and which account in the sentence immediately above each command.** If the
command reaches another machine, give the `ssh -t host ...` form (`-t` lets `sudo` prompt); if the
operator is already there, give the plain local command. Never offer both and make them choose.

If the work belongs to a service account, the `sudo` line needs `sudo -u <that account>`
explicitly. Its absence is silent: the command succeeds and leaves root-owned files behind.

## Rule 0c: one command per block, and the first character is the command

No comment line, no blank line, no second command, no trailing `# explanation`. The operator copies
the block whole. Anything else in it is something they must edit out first, and hand-editing a
`sudo` line is exactly when an absolute path gets mangled.

Two commands means two blocks, each with its own sentence above it. Never a numbered list inside one
block.

## Rule 0d: a command written in a sentence is handed over too

Chat is not informal. A runnable-looking fragment in backticks in an ordinary sentence will be
pasted, because the sentence is what the operator is reading. A half-command like
`` `secret --app calendar` reprints it `` gets pasted and fails as "command not found".

Two safe forms only: the whole command in its own block with host and account above it, or a plain
description of the capability with no runnable-looking fragment ("the admin tool can reprint the
secret").

## Rule 0e: run it as the account that will run it

Running a handover as the account that wrote it, in the repository that account owns, passes while
hiding three whole classes of failure:

| What breaks for them | Why your run cannot see it |
|---|---|
| `$HOME` inside the script expands to the wrong home | yours is the right home |
| a tool writes scratch files into a directory they cannot write | you own that directory |
| a private clone or API call has no credentials in their scope | your account is already authenticated |

Rule 0 binds paths inside the script, not only the handed-over line. A faultless absolute
invocation can still run a script that reads `${HOME}/.local/...` three lines in.

The strongest fix is to run the work as the account that owns it: hand over
`sudo -u <account> -H`, which gives the toolchain, the credential helper and the home directory all
at once. To test before handing over:

```bash
env -i HOME=/srv/app PATH=/usr/bin:/bin bash /abs/path/script.sh status
```

That catches the first and third rows. The second has to be reasoned about: does anything in the
script write to a path you own rather than one the runner owns? Scratch belongs in `mktemp -d`,
never in the author's repository.

Silence tools' update notices while you are at it (npm, pip and others print them). Read in the
middle of an operator run, a "new version available" banner looks like an instruction.

## The rule: one script, phase subcommands

For anything past a couple of commands, or with ordering, pause points or an abort path, do not emit
paste-blocks. Write an idempotent script, show its full content inline, and hand back exactly one
command per phase, run from a private copy the operator saved (see "Three roles" below):

```bash
sudo bash /root/task-cutover.sh flip
```

**Prefer an existing, reviewed admin command** where one already does the job. A fresh script is new
code for root to run; an installed tool was reviewed when it was installed.

1. **One script, phase subcommands.** Pause points become phases (`prepare` / `flip` / `rollback` /
   `status`) in one file, so each operator action is a single argument change - and the abort path
   is a phase too, not a block hunted from scrollback.
2. **Idempotent by construction.** Every step guards itself (`id u || useradd`, `install -d`,
   `[ -d .git ] || git clone`, `restart` over `start`). A partial failure is fixed by re-running the
   same command, never by the operator judging which half-finished steps to skip.
3. **The script checks itself.** `set -euo pipefail`, a root check with a usage hint, loud failure
   messages that name the remedy. Run `bash -n` on it before handing it over.
4. **Shell-proof.** A `bash script.sh` invocation is immune to the operator's interactive shell,
   which paste-blocks are not.
5. **Root runs only bytes the operator approved, from a copy only they control.** Never a fixed
   name in `/tmp`: on a shared machine another account can pre-create or predict it and get its own
   code run as root. The script stays private (`0700`, owned by root or the operator), and any
   scratch space is made fresh with `mktemp -d` for that run.
6. **`cd /` right after the root check.** The operator usually invokes from their own home, which a
   service account often cannot enter. `runuser` then fails loudly and `sudo -u` silently leaves the
   child in an unreadable directory. After `cd /`, keep every path in the script absolute.

A single self-contained command (`sudo bash /root/task.sh status`, one `systemctl status`) may be
given bare - but Rule 0 still binds it. The bare one-liner is where Rule 0 was learned.

## Three roles, and which bytes run

Every privileged handover has three parts, and naming them stops one being mistaken for another:

1. **Who PROPOSES the bytes** - usually you, the agent.
2. **Who APPROVES them** - the operator, by reading them.
3. **WHICH BYTES RUN** - what root actually executes.

Approval is only worth something if (3) is exactly what (2) read. Saving a reviewed copy does not
make the operator its author; its only value is that the proposing account cannot change it after
approval.

- **Short one-off:** put the content inline, and have the operator save it into a location only they
  control. The bytes they read are the bytes that run.
- **A file that stays under your control after review** (too long to paste) is pinned to a full
  sha256 of the independently approved version - not a digest you printed next to it yourself,
  which only pins whatever you wrote.
- **The parent stays private.** Dropping privilege (`runuser -u <account>`) starts a child as that
  account; it needs its own child and the files it opens, never the parent. No shared handover
  directory. Grant the account access only to the one input it reads.
- **No fixed `/tmp` names, anywhere.** Staging is `mktemp -d`, made by the privileged process.
- **Recurring privileged work** goes on your durable list (Rule 7) as an installed, root-owned
  command. A newly proposed script should only go there once approval is bound to its content, host
  and account, so a material change invalidates it.

**Copy, check, run.** A sha check makes a writable directory such as `/tmp` acceptable as the
SOURCE of a script, never as the place root runs it from: checking and running are two steps on
one path, and the file can be swapped between them. So copy it into a root-only location
(`sudo install -o root -g root -m 0700 <source> /root/task.sh`), check the COPY against the
approved full sha256 with `sha256sum --check`, then run the copy. It is complete only when
everything root executes is covered (a parent that runs other files as root verifies a reviewed
hash list for all of them first), and when the hash comes from the review, not from the agent
that wrote the script. For anything that recurs, prefer an installed, root-owned tool reviewed
once over a fresh script each time.

**(a) A short private one-off.** Show the script inline, then hand over two commands. The operator
runs the first, pastes the script, and presses Ctrl-D:

```bash
sudo sh -c 'umask 077; cat > /root/fix-timer.sh'
```

```bash
sudo bash /root/fix-timer.sh apply
```

For anything past about five lines, state the script's full sha256 alongside it, and have the
operator check the saved copy with `sudo sha256sum /root/fix-timer.sh` between the two commands. A
very short script can be read back with `sudo cat` instead. Their reading of the content is still
the main control; the read-back only catches paste corruption, never a bad script.

**(b) A private parent that drops to a service account's helper.** Root does one root-only step,
then the work belongs to the account, run as itself, reading one input root prepared:

```bash
#!/usr/bin/env bash
set -euo pipefail
[ "$(id -u)" -eq 0 ] || { echo "FAIL: run with sudo" >&2; exit 2; }
cd /
install -d -o root -g root -m 0755 /srv/reports
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
printf '%s\n' "/srv/reports" > "$stage/target"
chown appuser "$stage" "$stage/target"
runuser -u appuser -- /opt/app/bin/publish --target-file "$stage/target"
```

The operator saves it as in (a). The account never sees the parent, and no shared directory exists.

**(c) A recurring installed operation.** The work is already an installed, root-owned command
(`/usr/local/sbin/app-release`), so there is nothing to propose: hand over the invocation, put it on
the durable list with a check that fails until the work is done, and let what runs be the file that
was reviewed when it was installed.

## Rule 6: a handover must survive to the end of the session

A command handed over mid-session is buried under everything that follows. By the time the operator
is ready, it is thirty steps up the transcript.

At the end of the session, re-emit every handover issued:

1. **Verbatim.** Never retyped or tidied: a retyped `sudo` line is a different command, and the
   retyped one is the one with the typo in the path.
2. **Numbered in run order**, with dependencies stated ("2 needs 1 to have succeeded").
3. **One line each:** what it does, and what stays broken if it is skipped. That lets a tired reader
   triage three commands down to the one that matters tonight.
4. **Outstanding and already-run kept apart.** A command the operator confirmed running is listed as
   done, not re-offered. Re-offering is how something non-idempotent gets run twice.
5. **Say the empty case out loud:** "No operator commands outstanding." Silence cannot distinguish
   "there were none" from "I forgot".

## Rule 7: put it on a durable list too, with a check that decides done

Printing gets a command to the end of the session. It does not get it to tomorrow, or out of a
session the operator closed. If you keep a durable task list or queue, add every handover to it as
well - and give each item a **verify**: a read-only command that fails while the work is undone and
passes once it is done. That is what lets the item close itself instead of sitting there forever.

The verify is where this goes wrong:

1. **A proxy.** Ask "could this be true if the work were not done?", never "would this be true if it
   were?". Timestamps, file existence and the exit code of the command that was meant to do the work
   can all be satisfied without the work happening.
2. **A check that can never pass.** It must be runnable by whoever runs the check. A test that reads
   a file in another account's private home fails identically before and after. Run the verify by
   hand first and confirm it fails for the right reason.
3. **A hidden shell.** If your list runs checks without a shell, a pipe, redirect, glob or `$VAR` is
   passed as a literal argument. Use one command, or `bash -c '...'` deliberately.

**If you cannot write an honest verify, do not file the item.** A check that cannot tell done from
not-done either closes work nobody did or sits open forever. Print the command in the session, and
say in one line why it is not on the list.

## Rule 8: a script's "next steps" is a claim - compute it, or do not print it

`Next: do X` asserts that X is outstanding. Printed unconditionally, it is an assertion nobody
checked. One setup script ended with three "next" actions that were all already done; the operator
read three things to do and possibly debug, and the real number was zero.

A script that names next steps checks each one and prints its state:

```
  [done]  config already lists the service account
  [TODO]  prepare has not run - sudo bash /opt/tool/setup.sh prepare
  [?]     secrets store contents - not checkable from this account
```

- `[done]` - checked and already satisfied. The most valuable line on screen: work the reader now
  does not do.
- `[TODO]` - checked and genuinely outstanding, with its command.
- `[?]` - cannot be checked from here. Say why, and what would check it. Never promote an unknown to
  a TODO.

State the empty case: "Nothing outstanding - this was the last step."

The check that decides `[done]` from `[TODO]` is the same measurement Rule 7 needs as a verify. A
script that cannot express the check has not earned the right to print the TODO either: if you
cannot say how the reader would know the step is done, they cannot know either.

This does not mean every script grows a status engine. One honest `[?]` beats three confident wrongs.
