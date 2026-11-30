## Why

While verifying stool colours, the OpenAI agent heard "o Teste fez um cocó mostarda", set the colour on the diaper recorded a minute before instead of logging a new one, and added the stool type "normal" that nobody said. The prompt never told it to keep to what was said, nor that a new poop is a new diaper.

## What Changes

- The prompt tells the agent to fill only what the person said, with no defaults for stool type, colour, amount, side, unit or notes.
- The prompt tells the agent that a sentence saying the baby pooped or peed is a new diaper, logged with the diaper tool, and that set_stool is only for the answer to the stool question.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `voice-assistant`: a new requirement for these prompt rules.

## Impact

- `llm.py` prompt text and its test. No change to tools or data.
