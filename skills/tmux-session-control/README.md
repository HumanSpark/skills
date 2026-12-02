# tmux Session Control

Drives other live Claude Code sessions through tmux safely - reconnecting an MCP server, running a slash command, or checking what a session is doing - without typing over someone's unsent message or interrupting work in progress. Use when the user says "reconnect the MCP in all my sessions", "update all open sessions", "they're all in tmux, can you do it", "run /mcp everywhere" or "send /compact to that session", after changing an MCP server's code (each running session keeps the version it started with until reconnected), and before any tmux send-keys into a pane that runs Claude Code.

Full guide, examples and a copy-to-install version: https://humanspark.ai/tmux-session-control/

## Install

This folder is the whole skill: `SKILL.md`. See the [main README](../../README.md) for install steps in Claude, Claude Code and other assistants.

## Licence

[CC BY 4.0](../../LICENSE). Free to use, share and adapt, with credit to [HumanSpark.ai](https://humanspark.ai/).
