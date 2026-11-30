## ADDED Requirements

### Requirement: Status tool for assistants
The integration SHALL offer LLM agents that use the Assist API a tool that returns one baby's current status. The status SHALL contain:
- for each enabled tracker, the last entry with its title, local time and minutes ago, and today's count and total;
- the running timers with their start;
- the latest measurements;
- each active medication's last dose, next dose and whether a dose is due.

The tool SHALL take the baby as the logging tools do.

#### Scenario: Last side
- **WHEN** the last breastfeed was on the right at 21:30 and the agent asks for the status
- **THEN** the status gives the last breastfeeding entry with side right and time 21:30

#### Scenario: Today's diapers
- **WHEN** five diapers were changed today
- **THEN** the status gives five as today's diaper count

### Requirement: Entries tool for assistants
The integration SHALL offer LLM agents a tool that lists a baby's entries in a period, optionally of one tracker, with each entry's title, local start and end, and fields. Periods SHALL be at most 31 days. Results SHALL be at most 200 entries, with a flag when more exist.

#### Scenario: Yesterday's bottles
- **WHEN** the agent lists yesterday's bottle entries
- **THEN** it gets yesterday's bottles only, oldest first, with their amounts

#### Scenario: Period too long
- **WHEN** the agent asks for a period of 40 days
- **THEN** the tool returns an error saying the limit is 31 days

### Requirement: Questions to the built-in agent
The built-in agent SHALL answer, in Portuguese and English, questions about:
- a tracker's last entry and how long ago it was;
- the last breastfeeding side;
- how long a running timer has run;
- today's count, millilitres or time of a tracker;
- the latest measurement;
- whether a medication was given today and when its next dose is.

With one baby the name SHALL be optional. When the tracker is not enabled or has no entries, the reply SHALL say so.

#### Scenario: Qual foi o último lado
- **WHEN** the last breastfeed was on the right at 21:30, it is 23:40, and the agent hears "qual foi o último lado?"
- **THEN** the reply says the right side, at 21:30, 2 hours and 10 minutes ago

#### Scenario: Quantas fraldas hoje
- **WHEN** five diapers were changed today and the agent hears "quantas fraldas hoje?"
- **THEN** the reply says five diapers today

#### Scenario: Há quanto tempo está a dormir
- **WHEN** a sleep timer has run for 40 minutes and the agent hears "há quanto tempo está a dormir?"
- **THEN** the reply says 40 minutes, since the start time

#### Scenario: Já deu a vitamina D
- **WHEN** today's 09:30 dose of "Vitamina D" was given at 09:35 and the agent hears "já deu a vitamina D?"
- **THEN** the reply says it was given at 09:35 and gives the next dose

#### Scenario: No entries yet
- **WHEN** no sleep was ever recorded and the agent hears "quando foi o último sono?"
- **THEN** the reply says there is no sleep recorded yet

#### Scenario: Built-in questions keep working
- **WHEN** the agent hears "qual é a temperatura da sala"
- **THEN** it is not answered by Baby Calendar
