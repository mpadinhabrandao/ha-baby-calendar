# Proposal

## Why

Saying "o Duarte fez um coco" today has two problems:
- **The built-in agent does not understand it.** Its sentences have neither the article ("um") nor the spelling without an accent ("coco"), so the request goes to the LLM or fails.
- **No stool type is asked for.** When a dirty diaper is understood ("o Duarte fez cocó"), it is recorded without a stool type and nobody asks. The diaper card does ask: after a dirty diaper it offers the stool types for 10 minutes.

By voice, the stool type is lost.

## What Changes

- **More diaper phrasings for the built-in agent:**
  - "fez um cocó" and "fez um coco", without the accent too;
  - "fez xixi e cocó";
  - "fez um cocó mole", "fralda com cocó líquido";
  - in English, "pooped", "did a poop", "had a dirty diaper".
- **The built-in agent asks for the stool type.** When a dirty or mixed diaper is recorded without one, the reply ends with a question: "Registei fralda com cocó para Duarte às 12:30. Como era o cocó: normal, mole, duro ou com diarreia?". Where Home Assistant keeps a conversation open after a reply that ends in "?", a voice assistant listens again without the wake word. Otherwise the answer is said as a new request. In either case the answer counts if it comes within 10 minutes.
- **The answer sets the type.** A stool answer on its own ("mole", "era normal", "com diarreia", "soft", "it was runny") sets it on the baby's latest dirty diaper of the last 10 minutes, through the same code as the stool buttons. The reply confirms it: "Cocó mole registado.". Without such a diaper, the reply explains why, as the buttons' error does.
- **LLM agents** get a tool, `baby_calendar__set_stool(baby?, stool)`, through the same code. The diaper tool's result for a dirty diaper without a type carries `"ask": "stool"`. The prompt says to ask how the stool was and to set it with that tool.
- README: the new sentences and the question.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `voice-assistant`: adds the stool type follow-up for both agents and more diaper phrasings. Only ADDED requirements.

## Impact

- `custom_components/baby_calendar/intents.py`: `BabyCalendarSetStool`, and the question in the diaper reply.
- `custom_components/baby_calendar/voice.py`: the texts.
- `custom_components/baby_calendar/llm.py`: the tool, the `ask` flag and the prompt line.
- `sentences/pt.yaml` and `en.yaml`.
- `tests/test_intents.py`, `tests/test_llm.py`.
- `README.md`.
- Recording reuses `async_set_stool`; no change to the store, the services or the cards.
