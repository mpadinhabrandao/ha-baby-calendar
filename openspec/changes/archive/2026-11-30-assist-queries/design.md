# Design

## Context

Each baby's coordinator already holds what the dashboard shows:
- per tracker: the last event (`<tracker>_last`), today's counts and totals (`*_today`), running timers (`<tracker>_running`), and measurement values (`weight`, `length`, `temperature` with `*_last`);
- per medication: last dose, doses today, next dose, and due, kept by the medication sensors and the schedule code.

The `list_events` action lists a period's entries with their fields. `voice.py` holds code shared by the LLM tools and the built-in intents: baby resolution, descriptions and texts.

## Goals / Non-Goals

**Goals:**
- Answer the common night-time questions by voice with both agents, from the same numbers the dashboard shows.

**Non-Goals:**
- Charts, averages or trends ("está a beber mais do que ontem?"). An LLM can work these out from `list_entries` if it wants.
- Writing anything.

## Decisions

### One status, built once, used by both agents
`voice.status(hass, entry)` returns a plain dict built from `entry.runtime_data.coordinator.data` and the medication schedule, without database access:
- per enabled tracker: the last entry with its title, local time, minutes ago, side or amount and duration; today's count and total;
- running timers with their start and minutes so far;
- measurements with value and time;
- per active medication: last dose, next dose, due, and doses today.

The LLM tool returns it as is. The intents pick the fields they need and phrase them.

- Alternative: a tool per question. Rejected: the model handles phrasing; one status call answers a follow-up without another call.

### `list_entries` through the store
`baby_calendar__list_entries(baby?, start, end, tracker?)` lists the entries of a period with the existing `store.list_events`, the same data as the `list_events` action. Each entry has its title, local start and end, and its fields. Periods are capped at 31 days, and results at 200 entries with a "truncated" flag, so a reply stays small.

### Built-in questions as intents with spoken answers
The question intents are:
- `BabyCalendarLast` with a `tracker` slot;
- `BabyCalendarLastSide`;
- `BabyCalendarHowLongAgo` with `tracker`;
- `BabyCalendarRunningFor` with `tracker`;
- `BabyCalendarToday` with `tracker` and `measure` (count, ml or time);
- `BabyCalendarMeasurement` with `tracker`;
- `BabyCalendarMedicationStatus` with `medication`.

The tracker words ("fralda", "mamada", "biberão", "sono", "peso"…) are fixed lists in the templates, with `out` set to the tracker key. Durations are spoken as "2 horas e 10 minutos" or "2 hours and 10 minutes". Times are spoken as "às 21:30" or "at 21:30".

### Exposure
As for the logging tools, the query tools do not depend on exposed entities. They answer only about Baby Calendar's own babies.

## Risks / Trade-offs

- [Question sentences collide with built-in ones, such as "qual é a temperatura" for a thermostat] → Our questions name a baby concept and use "última" or "do bebé" for measurements ("qual foi a última temperatura", "que temperatura tem o bebé"). Tests check that the built-in "qual é a temperatura da sala" still goes to its own intent.
- [A long status makes the LLM reply long] → The prompt asks for short answers. The status leaves out disabled trackers.

## Migration Plan

None: read-only. Install and restart.
