## ADDED Requirements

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

## MODIFIED Requirements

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
