# Tasks

## 1. Colours and diapers

- [ ] 1.1 Add the stool colour options (`id`, `name`, `swatch`, `active`), the six defaults named in Home Assistant's language and written on first setup, and the options flow menu to add, edit (name and swatch, colour selector) and remove; tests for Defaults, Renamed and Removed
- [ ] 1.2 Add `color` to the diaper's log and update fields, validated against the baby's active colours and rejected on wet diapers; the colour in the calendar title (current name, also for removed colours); `services.yaml` and translations; tests for Dirty with colour, Colour on a wet diaper, Corrected to wet and the title scenarios
- [ ] 1.3 Add the colour buttons with `stool_color`, `async_set_stool_color`, and the prompt sensor with `needs_type` and `needs_color`; tests for the button and prompt scenarios

## 2. Cards

- [ ] 2.1 Send the active colours in `baby_calendar/subscribe_babies`; test the Colour renamed scenario
- [ ] 2.2 Diapers card: optional type and colour rows from `needs_type` / `needs_color`, colour chips with their swatch, a close button per diaper and device; i18n; Vitest and e2e for the card scenarios; rebuild the bundle

## 3. Voice

- [ ] 3.1 Generate the colour list in the sentence files; colours in the diaper sentences and in `BabyCalendarSetStool` (type, colour or both); the new question; tests for the voice scenarios in Portuguese and English
- [ ] 3.2 LLM: `color` in the diaper tool and in `set_stool` (type and/or colour), colour names in the prompt, colour in the status and entries; tests for LLM colour
- [ ] 3.3 Run the full `pytest`, `ruff check`, `tsc`, Vitest and e2e

## 4. Documentation

- [ ] 4.1 README: colours in the diaper section, the options, the card and voice
- [ ] 4.2 Run `openspec validate stool-colors --strict`

## 5. Real instance

- [ ] 5.1 After the merge, install through the Marketplace and restart. On the Teste baby:
  - check the six colours in the options and rename one;
  - in Chrome, tap "Cocó", then a type and a colour in the Diapers card, and check the title in the calendar;
  - through the Assist pipeline, "o Teste fez um cocó mole e amarelo" and "fez cocó" then "verde", checking `list_events`.

## Workflow follow-up

- Archive the change with `openspec archive stool-colors --yes`, in its own PR.
