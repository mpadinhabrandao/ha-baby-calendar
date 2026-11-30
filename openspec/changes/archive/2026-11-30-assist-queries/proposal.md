# Proposal

## Why

By voice the parents can record entries but not ask about them. At night, with the baby in their arms, the common questions are:
- "Qual foi o último lado?";
- "Há quanto tempo mamou?";
- "Quantas fraldas hoje?";
- "Já deu a vitamina D?".

Today the answers mean opening the dashboard. An LLM agent can read sensors only if they are exposed, and it does not know which ones matter. The built-in agent cannot answer at all. Voice is complete when it can both record and answer.

## What Changes

- **LLM tools.** Agents that use the Assist API get two tools:
  - `baby_calendar__get_status` returns one baby's current picture: for each enabled tracker, the last entry (title, time, how long ago, side or amount), today's count and total (ml, minutes), running timers, the latest measurements, and each active medication's last and next dose and whether a dose is due;
  - `baby_calendar__list_entries` returns the entries of a period, optionally of one tracker, for questions like "o que comeu ontem?" or "quantas vezes mamou esta noite?".
- **Prompt hint.** The prompt says to use these tools for questions about the babies instead of guessing or reading other entities.
- **Built-in agent questions** in Portuguese and English, each answered in a sentence:
  - **Last entry of a tracker:** "quando foi a última fralda / mamada / o último biberão / sono?". For example: "A última mamada foi à direita, às 21:30, há 2 horas e 10 minutos, durante 15 minutos."
  - **Last breastfeeding side:** "qual foi o último lado?" / "que mama foi a última?"
  - **How long ago:** "há quanto tempo mamou / bebeu / mudou a fralda?"
  - **Running timer:** "há quanto tempo está a mamar / a dormir?"
  - **Today:** "quantas fraldas hoje?", "quanto bebeu hoje?" (ml), "quantas mamadas hoje?", "quanto dormiu hoje?"
  - **Latest measurements:** "quanto pesa?", "qual foi a última temperatura?"
  - **Medications:** "já deu a vitamina D?" / "quando é a próxima vitamina D?"
- **Matching rules.** With one baby the name is optional. A tracker that is not enabled, or that has no entries yet, gets a reply saying so.
- README: the Voice assistant section gains the questions.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `voice-assistant`: adds query tools for LLM agents and questions for the built-in agent. Only ADDED requirements.

## Impact

- `custom_components/baby_calendar/llm.py`: two tools and the prompt hint.
- `custom_components/baby_calendar/voice.py`: building the status from the coordinator's data and the medication sensors, shared by both agents, plus answer texts in `en` and `pt`.
- `custom_components/baby_calendar/intents.py`: question intents.
- `sentences/pt.yaml`, `sentences/en.yaml`: question sentences.
- `tests/test_llm.py`, `tests/test_intents.py`.
- `README.md`.
- Read-only: no change to the store, services or cards.
