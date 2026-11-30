## MODIFIED Requirements

### Requirement: Event titles
Each calendar event SHALL have a title made of an emoji identifying the kind of event followed by its details, in the language of the Home Assistant instance:
- the diaper content, stool type and stool colour;
- the bottle amount and content;
- the breastfeeding side and duration;
- the sleep duration.

An in-progress event SHALL say so instead of a duration. A tracker added by a later change SHALL define its own title.

#### Scenario: Dirty diaper
- **WHEN** a dirty diaper with the stool type soft is recorded on an English instance
- **THEN** its calendar title is "💩 Dirty diaper (soft)"

#### Scenario: Dirty diaper with colour
- **WHEN** a dirty diaper with the stool type soft and the colour yellow is recorded on an English instance
- **THEN** its calendar title is "💩 Dirty diaper (soft, yellow)"

#### Scenario: Bottle in Portuguese
- **WHEN** a 90 ml formula bottle is recorded on a Portuguese instance
- **THEN** its calendar title is "🍼 Biberão 90 ml fórmula"

#### Scenario: Sleep with duration
- **WHEN** a sleep of one hour and twenty minutes is finished
- **THEN** its calendar title contains the sleep emoji and the duration of 1 h 20 min

#### Scenario: Sleep in progress
- **WHEN** a sleep timer is running
- **THEN** its calendar title says the sleep is in progress
