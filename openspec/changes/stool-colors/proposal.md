# Proposal

## Why

A diaper records the stool type (normal, soft, hard, diarrhea), but not its colour. Parents and paediatricians look at the colour in the first weeks: black meconium turning green, then yellow, and red or very pale stools to report. The colour should be recorded from the card and by voice. The list of colours should not be fixed: each family or paediatrician may use other names or other colours.

## What Changes

- **Each baby has a list of stool colours**, edited in the baby's options: add, rename, change the swatch, remove.
  - The list starts with yellow / mustard, green, brown, black (meconium), red / with blood and white / pale, named in Home Assistant's language.
  - Each colour has a name and a swatch shown in the card.
  - A removed colour is no longer offered, but the diapers that had it keep showing its name, as removed medications keep theirs.
- **A dirty or mixed diaper MAY carry a colour**, besides the stool type. It is set:
  - through `log_diaper`;
  - through `update_event`;
  - with one button entity per active colour, on the latest dirty diaper of the last 10 minutes, as the stool type buttons do.
- **The stool prompt sensor** stays on while the latest dirty diaper of the last 10 minutes lacks a type or a colour. Its attributes say which ones are missing.
- **The Diapers card** asks, after a poop, for the type and the colour as two optional rows of chips; the colour chips show their swatch. Each row disappears once answered, and a close button hides the question.
- **Calendar titles** add the colour: "💩 Fralda com cocó (mole, amarelo)".
- **Voice, built-in agent:**
  - colours in the diaper sentences: "fez um cocó mole e amarelo", "fralda com cocó verde";
  - the question becomes "Como era o cocó? Diz a consistência e a cor, por exemplo mole e amarelo.";
  - the answer may give the type, the colour or both: "amarelo", "mole e amarelo", "era verde".
  - The colour list in the sentence files is generated from each baby's colours, like the medications.
- **Voice, LLM agents:**
  - `color` in the diaper tool and in `set_stool`, which becomes "set the stool type and/or colour";
  - the colour names in the prompt;
  - the colour in the status and the entries.
- The `baby_calendar/subscribe_babies` payload gains each baby's active colours with their id, name and swatch.
- README: colours in the diaper section, the options, the card and voice.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `diaper-tracking`: stool colour list, colour on a diaper, colour buttons, and the prompt sensor covering the colour.
- `baby-cards`: the Diapers card asks for the colour.
- `baby-card-data`: the subscription sends the colours.
- `calendar-view`: titles include the colour.
- `voice-assistant`: colours in sentences, the question, the answer and the tools.

## Impact

- `custom_components/baby_calendar/trackers/diaper.py`: fields, title, prompt sensor, colour buttons.
- `config_flow.py`: colour menu in the options (add, edit, remove), with a colour picker for the swatch.
- `const.py`, `button.py`, `binary_sensor.py`, `services.yaml`, `strings.json`, translations.
- `websocket.py`.
- `frontend/src/cards/diaper.ts`, `i18n.ts`, `types.ts`; the rebuilt bundle.
- `sentences/*.yaml`, `sentences.py` (colour list), `intents.py`, `llm.py`, `queries.py`, `voice.py`.
- Tests for each part.
- `README.md`.
- No database change: the colour is stored in the event's data, like the stool type.
