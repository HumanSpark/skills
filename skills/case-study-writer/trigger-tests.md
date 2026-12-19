# Trigger tests

Check by hand after changing this skill's description: start a fresh session, send each prompt, and see whether the skill loads. Every "should" prompt loads it; no "should not" prompt does.

## Should trigger

- User has a client interview transcript and wants a case study
- User has incomplete interview notes and asks to 'turn this into a case study'
- User wants to flag missing proof before client review

## Should not trigger

- User asks to write a case study from memory or invented results
- User wants to edit an existing case study (use writing-editor instead)
