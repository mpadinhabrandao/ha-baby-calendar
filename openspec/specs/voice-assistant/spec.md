# voice-assistant Specification

## Purpose

Let parents record entries by voice or chat through Home Assistant's conversation agents: tools for agents that use an LLM, with the babies as context, and the same rules, undo and calendar titles as the dashboard.

## Requirements

### Requirement: Logging tools for assistants
The integration SHALL offer tools to conversation agents that use Home Assistant's Assist LLM API to record an entry of each tracker, start and stop the timers of timed trackers, and record a dose of a medication by name. Each tool SHALL accept the same fields as the matching action, SHALL record through the same code as the action, and SHALL return what was recorded, as the calendar titles it, with the baby, the time and the entry id.

#### Scenario: Bottle by voice
- **WHEN** the assistant calls the bottle tool with 90 ml of formula and no time for the only baby
- **THEN** a bottle of 90 ml of formula is recorded now and the tool returns its calendar title, the time and the entry id

#### Scenario: Sleep timer
- **WHEN** the assistant calls the start sleep tool and later the stop sleep tool
- **THEN** a sleep is recorded from the start to the stop, as with the sleep switch

#### Scenario: Dose by name
- **WHEN** the assistant calls the dose tool with "paracetamol" and the baby has an active medication "Paracetamol"
- **THEN** a dose of Paracetamol is recorded

### Requirement: Time and notes
A tool SHALL accept an optional time, given either as a local date and time or as a number of minutes ago, and optional notes. Without a time the entry SHALL be recorded now.

#### Scenario: Minutes ago
- **WHEN** the assistant calls the diaper tool with a wet diaper and 10 minutes ago
- **THEN** the diaper change is recorded 10 minutes before now

#### Scenario: Both time forms
- **WHEN** a tool is called with both a time and minutes ago
- **THEN** nothing is recorded and the tool returns an error

### Requirement: Choosing the baby
A tool SHALL take the baby's name, matched without regard to case or accents. With one baby loaded the name MAY be left out. When no baby or more than one baby matches, the tool SHALL record nothing and SHALL return an error that lists the babies' names.

#### Scenario: Name left out
- **WHEN** only the baby "Duarte" is loaded and a tool is called without a baby
- **THEN** the entry is recorded for Duarte

#### Scenario: Two babies, no name
- **WHEN** babies "Alice" and "Bruno" are loaded and a tool is called without a baby
- **THEN** nothing is recorded and the error names Alice and Bruno

### Requirement: Only enabled trackers
The integration SHALL offer a tracker's tools only when the tracker is enabled on at least one loaded baby. It SHALL offer the dose tool only when a loaded baby has an active medication. It SHALL offer no tools when no baby is loaded, and none to APIs other than Assist. A tool called for a baby without that tracker enabled, or with a medication the baby does not have, SHALL record nothing and SHALL return an error.

#### Scenario: Diapers only
- **WHEN** the only baby has only the diaper tracker enabled and no medications
- **THEN** the tools offered are the diaper tool and the undo tool

#### Scenario: Tracker not enabled for the baby
- **WHEN** Alice has bottles enabled, Bruno does not, and the bottle tool is called for Bruno
- **THEN** nothing is recorded and the tool returns an error

### Requirement: Context for the assistant
With its tools, the integration SHALL give the assistant a prompt that:
- lists each loaded baby with its enabled trackers, its active medications with their doses, and its running timers with their side and start time;
- states the current local time;
- states that, while a timer runs, a sentence saying that the activity stopped refers to stopping that timer.

#### Scenario: Prompt contents
- **WHEN** the baby "Duarte" has diapers and bottles enabled and the medication "Vitamina D", "1 gota"
- **THEN** the prompt names Duarte, diapers, bottles, Vitamina D with 1 gota, and the current local time

#### Scenario: Running timer
- **WHEN** Duarte's breastfeeding timer has been running on the right side since 23:24
- **THEN** the prompt says that Duarte's breastfeeding timer is running on the right side since 23:24, and that stopping phrases refer to it

### Requirement: Undo by voice
The integration SHALL offer a tool that deletes an entry by the entry id a logging tool returned. Deleting SHALL follow the rules of the delete action.

#### Scenario: Undo a misheard bottle
- **WHEN** the bottle tool returned an entry id and the undo tool is called with that id
- **THEN** the bottle is deleted and no longer counts in today's totals

### Requirement: Built-in agent sentences
The integration SHALL let Home Assistant's built-in conversation agent record entries from fixed sentences in Portuguese and English:
- each tracker's entry;
- starting and stopping the timers of timed trackers;
- a dose of a medication by name.

A sentence MAY name the baby and MAY say how many minutes ago it happened. Without a name it SHALL apply to the only baby. Numbers SHALL be accepted with a comma or a point as the decimal separator.

#### Scenario: Bottle in Portuguese
- **WHEN** the only baby has bottles enabled and the built-in agent hears "bebeu um biberão de 90 ml de leite artificial"
- **THEN** a bottle of 90 ml of formula is recorded now

#### Scenario: Diaper some minutes ago
- **WHEN** the agent hears "mudei uma fralda molhada há 10 minutos"
- **THEN** a wet diaper is recorded 10 minutes before now

#### Scenario: Temperature with a comma
- **WHEN** the agent hears "tem 37,2 graus"
- **THEN** a temperature of 37.2 °C is recorded

#### Scenario: Sleep in English
- **WHEN** the agent hears "Alice fell asleep" and later "Alice woke up"
- **THEN** a sleep for Alice is recorded from the first sentence to the second

#### Scenario: Dose by name
- **WHEN** the baby has the active medication "Vitamina D" and the agent hears "dei a vitamina D"
- **THEN** a dose of Vitamina D is recorded

### Requirement: Spoken reply
Each sentence SHALL be answered in its language with what was recorded and at what time, or, for an entry with an end, from what time to what time. Otherwise it SHALL say why nothing was recorded:
- the baby is unknown or not named when there are several;
- the tracker is not enabled;
- the timer is already running or not running;
- the number cannot be read.

#### Scenario: Confirmation
- **WHEN** a bottle of 90 ml of formula is recorded by voice at 21:20 on a Portuguese pipeline
- **THEN** the reply says a bottle of 90 ml of formula was recorded at 21:20

#### Scenario: Stopped timer
- **WHEN** a breastfeeding timer started at 23:24 is stopped by voice at 23:54 on a Portuguese pipeline
- **THEN** the reply says the breastfeed was recorded from 23:24 to 23:54

#### Scenario: Tracker not enabled
- **WHEN** the agent hears "comeu sólidos" and the baby does not have solids enabled
- **THEN** nothing is recorded and the reply says solids are not enabled for the baby

### Requirement: Managed sentence files
The integration SHALL keep the sentences in `custom_sentences/pt/baby_calendar.yaml` and `custom_sentences/en/baby_calendar.yaml` in the configuration folder. It SHALL rewrite them, and reload the built-in agent, when a baby is added, renamed or removed or its medications change. Each file SHALL start with a header that marks it as generated. The integration SHALL NOT change or delete a file at those paths that lacks the header. It SHALL delete its files when the last baby is removed.

#### Scenario: New baby
- **WHEN** a baby "Bruno" is added next to "Alice"
- **THEN** the files list Alice and Bruno, and "Bruno adormeceu" starts Bruno's sleep timer

#### Scenario: A file of the user's
- **WHEN** `custom_sentences/pt/baby_calendar.yaml` exists without the header
- **THEN** it is left unchanged and a warning is logged

#### Scenario: Last baby removed
- **WHEN** the only baby is removed
- **THEN** both generated files are deleted

### Requirement: Undo by voice with the built-in agent
The built-in agent SHALL understand a sentence to undo, such as "desfaz o último registo" or "undo the last entry". It SHALL delete the most recent entry that a sentence recorded for the baby in the last 10 minutes. When there is none, it SHALL reply that there is nothing to undo.

#### Scenario: Undo a misheard bottle
- **WHEN** a bottle was recorded by voice 2 minutes ago and the agent hears "desfaz o último registo"
- **THEN** the bottle is deleted and the reply says so

#### Scenario: Nothing recent
- **WHEN** the last entry recorded by voice is 30 minutes old and the agent hears "desfaz o último registo"
- **THEN** nothing is deleted and the reply says there is nothing to undo

### Requirement: End of entries in tool results
For an entry with an end, such as a stopped timer, a tool's result SHALL also give the end time and the duration in minutes.

#### Scenario: Stopped timer result
- **WHEN** a breastfeeding timer started at 23:24 is stopped with the tool at 23:54
- **THEN** the result gives 23:24 as the time, 23:54 as the end and 30 as the duration in minutes

### Requirement: Timer phrasings
The built-in agent SHALL understand common ways of saying that a timed activity started or stopped:
- in Portuguese, "comecei a dar de mamar", "estou a dar de mamar", "parei de dar de mamar", "terminei de dar de mamar", "já mamou", "parei a mamada" and "já acordou";
- in English, "started feeding", "stopped feeding", "done feeding" and "finished feeding".

#### Scenario: Parei de dar de mamar
- **WHEN** the breastfeeding timer is running and the built-in agent hears "parei de dar de mamar"
- **THEN** the breastfeeding timer is stopped and the feed is recorded

#### Scenario: Comecei a dar de mamar
- **WHEN** no breastfeeding timer runs and the built-in agent hears "comecei a dar de mamar na direita"
- **THEN** a breastfeeding timer starts on the right side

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

### Requirement: Stool type by voice
When a dirty or mixed diaper is recorded by voice with neither a stool type nor a colour, the built-in agent's reply SHALL end with a question asking how the stool was, giving a type and a colour as an example when the baby has colours. Where Home Assistant keeps a conversation open after a question, the answer can follow without the wake word; otherwise it is a new sentence. A sentence that gives the stool type or the colour with the diaper SHALL record it and SHALL NOT ask.

#### Scenario: Asked and answered
- **WHEN** the agent hears "o Duarte fez um coco" and then "mole"
- **THEN** a dirty diaper is recorded, the first reply ends with "Como era o cocó? Por exemplo, mole e amarelo?", and the diaper gets the stool type soft

#### Scenario: Type said at once
- **WHEN** the agent hears "fez um cocó mole"
- **THEN** a dirty diaper with the stool type soft is recorded and the reply does not ask

#### Scenario: Wet diaper
- **WHEN** the agent hears "mudei uma fralda molhada"
- **THEN** the reply does not ask about the stool

#### Scenario: No colours
- **WHEN** a baby's colours were all removed and the agent hears "fez um cocó"
- **THEN** the reply asks only for the stool type

### Requirement: Stool type answer
A sentence that gives only a stool type, a stool colour or both SHALL set them on the baby's latest dirty diaper of the last 10 minutes, with the same rules as the stool type and colour buttons. It SHALL be answered with a confirmation or with why they could not be set.

#### Scenario: Asked and answered
- **WHEN** the agent hears "o Duarte fez um coco" and then "mole"
- **THEN** a dirty diaper is recorded and gets the stool type soft

#### Scenario: Too late
- **WHEN** the latest dirty diaper was recorded 20 minutes ago and the agent hears "mole"
- **THEN** no type is set and the reply says it is too late to add a stool type

### Requirement: Stool type tool for assistants
LLM agents SHALL get a tool that sets a stool type on the baby's latest dirty diaper of the last 10 minutes, with the same rules as the stool type buttons. The diaper tool's result for a dirty or mixed diaper without a stool type SHALL say that the type should be asked for, and the prompt SHALL tell the agent to ask and then set it.

#### Scenario: LLM asks
- **WHEN** the diaper tool records a dirty diaper without a stool type
- **THEN** its result says to ask for the stool type, and the set stool tool with soft sets it

### Requirement: More diaper phrasings
The built-in agent SHALL understand a dirty diaper said with an article or without accents, such as "fez um cocó", "fez um coco", "fez xixi e cocó" and "fez um cocó mole", and in English "pooped", "did a poop" and "had a dirty diaper".

#### Scenario: Fez um coco
- **WHEN** the agent hears "o Duarte fez um coco"
- **THEN** a dirty diaper is recorded for Duarte

### Requirement: Stool colour by voice
The built-in agent SHALL accept a stool colour, from the baby's active colours, in diaper sentences and in the answer to the stool question, alone or with the stool type. The stool question SHALL ask for both the consistency and the colour. LLM agents SHALL be able to give a colour by name when logging a diaper and when setting the stool type afterwards, and SHALL get the baby's colour names in the prompt.

#### Scenario: Colour in the sentence
- **WHEN** the agent hears "fez um cocó mole e amarelo"
- **THEN** a dirty diaper with the type soft and the colour yellow is recorded, and the reply does not ask

#### Scenario: Colour as the answer
- **WHEN** the agent hears "fez um coco" and then "verde"
- **THEN** the diaper gets the colour green and keeps asking nothing more

#### Scenario: Both in the answer
- **WHEN** the agent hears "fez cocó" and then "mole e amarelo"
- **THEN** the diaper gets the type soft and the colour yellow

#### Scenario: Renamed colour
- **WHEN** "amarelo" was renamed "mostarda" and the agent hears "fez um cocó mostarda"
- **THEN** the diaper gets that colour

#### Scenario: LLM colour
- **WHEN** the LLM logs a dirty diaper with the colour "Verde"
- **THEN** the diaper gets the colour green, matched without case

### Requirement: Only what was said
The assistant's prompt SHALL tell LLM agents to fill in only what the person said, with no default for any optional field, and that a sentence saying the baby pooped or peed is a new diaper. Setting the stool type and colour afterwards SHALL be described as only for the answer to the stool question.

#### Scenario: Prompt rules
- **WHEN** the prompt is built for a baby with diapers
- **THEN** it says to fill only what the person said, that a new poop is a new diaper, and that set_stool is only for the answer to the stool question
