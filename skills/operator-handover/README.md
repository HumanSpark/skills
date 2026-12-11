# Operator Handover

Decides whether a command should be handed to a human at all, and packages the ones that must be. First rule - if you can run it yourself, run it; hand over only what you genuinely cannot (sudo, a credential you lack, another machine, physical access, a human judgement). An irreversible action you can perform is a permission request, not a handover. For what survives that gate - absolute paths always, host and account named, one command per block, one idempotent script with phase subcommands instead of paste-blocks, run from a private copy the operator controls (never a fixed name in /tmp), tested as the account that will run it. Use whenever you are about to write a command for someone else to run, even one.

Full guide, examples and a copy-to-install version: https://humanspark.ai/operator-handover/

## Install

This folder is the whole skill: `SKILL.md`. See the [main README](../../README.md) for install steps in Claude, Claude Code and other assistants.

## Licence

[CC BY 4.0](../../LICENSE). Free to use, share and adapt, with credit to [HumanSpark.ai](https://humanspark.ai/).
