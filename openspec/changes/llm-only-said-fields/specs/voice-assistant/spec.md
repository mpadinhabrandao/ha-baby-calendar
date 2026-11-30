## ADDED Requirements

### Requirement: Only what was said
The assistant's prompt SHALL tell LLM agents to fill in only what the person said, with no default for any optional field, and that a sentence saying the baby pooped or peed is a new diaper. Setting the stool type and colour afterwards SHALL be described as only for the answer to the stool question.

#### Scenario: Prompt rules
- **WHEN** the prompt is built for a baby with diapers
- **THEN** it says to fill only what the person said, that a new poop is a new diaper, and that set_stool is only for the answer to the stool question
