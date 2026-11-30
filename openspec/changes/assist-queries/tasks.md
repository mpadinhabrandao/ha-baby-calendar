# Tasks

## 1. Status and entries

- [ ] 1.1 Add `voice.status(hass, entry)` from the coordinator's data and the medication schedule, and spoken duration and time texts in `en` and `pt`; unit tests of the status for every tracker kind and a medication
- [ ] 1.2 Add `baby_calendar__get_status` and `baby_calendar__list_entries` to `llm.py`, with the 31-day and 200-entry limits, and the prompt hint; tests for the Last side, Today's diapers, Yesterday's bottles and Period too long scenarios

## 2. Built-in questions

- [ ] 2.1 Add the question intents to `intents.py` and their sentences to `sentences/pt.yaml` and `en.yaml`, with tracker word lists
- [ ] 2.2 Tests for every Questions scenario, an English question per intent, and that "qual é a temperatura da sala" and "que horas são" are not ours; run the full `pytest` and `ruff check`
- [ ] 2.3 README: the questions in both languages, and that the LLM tools answer free questions
- [ ] 2.4 Run `openspec validate assist-queries --strict`

## 3. Real instance

- [ ] 3.1 After the merge, install through the Marketplace and restart. For the Teste baby, through the Assist pipeline:
  - "qual foi o último lado?", "quantas fraldas hoje?" and "já deu o medicamento?", checking `processed_locally` and the answers against `list_events`;
  - a free question to OpenAI, "quantas vezes mamou nas últimas 6 horas?", checking the answer against `list_events`.

## Workflow follow-up

- Archive the change with `openspec archive assist-queries --yes`, in its own PR.
