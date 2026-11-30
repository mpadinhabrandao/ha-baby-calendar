## ADDED Requirements

### Requirement: Stool type by voice
When a dirty or mixed diaper is recorded by voice without a stool type, the built-in agent's reply SHALL end with a question asking how the stool was. Where Home Assistant keeps a conversation open after a question, the answer can follow without the wake word; otherwise it is a new sentence. A sentence that gives the stool type with the diaper SHALL record it and SHALL NOT ask.

#### Scenario: Asked and answered
- **WHEN** the agent hears "o Duarte fez um coco" and then "mole"
- **THEN** a dirty diaper is recorded, the first reply ends with a question about the stool, and the diaper gets the stool type soft

#### Scenario: Type said at once
- **WHEN** the agent hears "fez um cocó mole"
- **THEN** a dirty diaper with the stool type soft is recorded and the reply does not ask

#### Scenario: Wet diaper
- **WHEN** the agent hears "mudei uma fralda molhada"
- **THEN** the reply does not ask about the stool

### Requirement: Stool type answer
A sentence that gives only a stool type SHALL set it on the baby's latest dirty diaper of the last 10 minutes, with the same rules as the stool type buttons, and SHALL be answered with a confirmation or with why the type could not be set.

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
