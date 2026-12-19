# Trigger tests

Check by hand after changing this skill's description: start a fresh session, send each prompt, and see whether the skill loads. Every "should" prompt loads it; no "should not" prompt does.

## Should trigger

- User pastes a blog draft and says 'check my facts'
- User provides a report and source documents
- User asks 'is this accurate against the source'

## Should not trigger

- User asks for fact-checking without providing sources
- User wants general prose editing (use writing-editor)
