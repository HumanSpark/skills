# Trigger tests

Check by hand after changing this skill's description: start a fresh session, send each prompt, and see whether the skill loads. Every "should" prompt loads it; no "should not" prompt does.

## Should trigger

- user says 'roll call' or 'stand-up' or 'what's everyone doing'
- user comes back after time away: 'catch me up across projects'
- user asks 'is anything waiting on me right now' (quick mode)

## Should not trigger

- user asking about one specific session (use SendMessage to that session)
- user wants a git log across projects (use git tools instead)
