---
name: tmux-session-control
description: Drives other live Claude Code sessions through tmux safely - reconnecting an MCP server, running a slash command, or checking what a session is doing - without typing over someone's unsent message or interrupting work in progress. Use when the user says "reconnect the MCP in all my sessions", "update all open sessions", "they're all in tmux, can you do it", "run /mcp everywhere" or "send /compact to that session", after changing an MCP server's code (each running session keeps the version it started with until reconnected), and before any tmux send-keys into a pane that runs Claude Code.
license: "CC BY 4.0. Credit: tmux Session Control, a free skill from HumanSpark.ai (https://humanspark.ai/tmux-session-control/)"
---

# tmux Session Control

**Typing into another session's pane is typing as its owner.** Whatever is already in the prompt box becomes
part of what you send.

A typical case: a fix to a local MCP server reached every new session, but eleven long-running sessions kept the
old server process and failed on lookups that touched the new feature. Reconnecting each one through tmux worked -
until one pane held a pasted, unsent message. The `/mcp` typed into it was appended to that message, Enter
submitted the lot, and the session was renamed to a sentence while the message itself was never delivered.

## Why sessions go stale

Claude Code starts each local (stdio) MCP server once, when the session starts, and keeps that process for the
session's whole life. After the server's code changes, old sessions keep running the old code. Find them by the
server processes' start times (`ps -o lstart= -p <pid>`). The fix is `/mcp` -> the server -> Reconnect: it
restarts the server only, and the conversation is kept.

## Three checks before any key

1. **Is it busy?** If the bottom of the pane (`tmux capture-pane -p -t <session>`) shows "esc to interrupt", a
   turn is running. Skip it: keys sent now arrive as a queued message.
2. **Is there a draft in the prompt box?** Text after the `❯` marker may be someone's unsent message. Claude Code
   also shows a suggested next prompt there, in dim text, which is safe to type over. Plain capture cannot tell
   them apart: capture with colours (`tmux capture-pane -e -p`) and treat any text that is not inside a dim span
   (`ESC[2m ... ESC[0m`) as a draft. Look only between the last two horizontal rules - the rule above the box can
   carry the session's name. If there is a draft, skip the pane and tell the user.
3. **Is it your own pane?** Never type into the pane you are running in; ask the user to do it after your turn.

## Reconnecting an MCP server in one pane

After the three checks pass:

1. Send `/mcp`, then Enter. Capture the pane and confirm the "MCP servers" list is showing.
2. Send Down one step at a time, capturing after each, until the line with the `❯` cursor is the server you want.
   Menu order differs per project, so never count steps in advance.
3. Enter opens the server. Move Down until the cursor is on "Reconnect", then Enter.
4. Confirm the pane shows "Reconnected to <server>", and that the server process now has a fresh start time.

At any unexpected screen, send Escape (twice to leave a submenu) and stop. Press Enter only on something you have
just seen on screen.

## Verify the batch

After going through every session, list the server processes and their start times again. Report which sessions
were updated, which were skipped (busy, draft, your own) and what the user still has to do in those.

## If something went wrong

Look at the pane's scrollback (`tmux capture-pane -p -S -60`) before doing anything else. Undo what you can see -
`/rename <old name>` restores a session name; Ctrl+C clears a non-empty prompt. Recover any lost text from the
scrollback, tell the user exactly what happened, and let them decide whether a lost message should be re-sent: it
may have been superseded.
