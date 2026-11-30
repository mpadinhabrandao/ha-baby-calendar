## ADDED Requirements

### Requirement: Stool colours
A baby with the diaper tracker SHALL have a list of stool colours, each with a name and a swatch, kept in the baby's options. The list SHALL start with yellow, green, brown, black, red and white, named in the language of the Home Assistant instance. The user SHALL be able to add a colour, rename it, change its swatch and remove it.

#### Scenario: Defaults
- **WHEN** a baby with the diaper tracker is added on a Portuguese instance
- **THEN** its stool colours are amarelo, verde, castanho, preto, vermelho and branco

#### Scenario: Renamed
- **WHEN** "amarelo" is renamed "mostarda" and a diaper had that colour
- **THEN** that diaper's title shows "mostarda"

#### Scenario: Removed
- **WHEN** "branco" is removed and an earlier diaper had it
- **THEN** "branco" is no longer offered, has no button, and the earlier diaper's title still shows "branco"

### Requirement: Stool colour
A diaper change with the content dirty or both MAY carry a stool colour, one of the baby's active colours. A colour SHALL be rejected on a wet diaper change or when it is not an active colour of the baby. Correcting a diaper change to the content wet SHALL remove its colour.

#### Scenario: Dirty with colour
- **WHEN** a dirty diaper change is logged with the stool type soft and the colour yellow
- **THEN** the recorded event carries the stool type soft and the colour yellow

#### Scenario: Colour on a wet diaper
- **WHEN** a wet diaper change is logged with a colour
- **THEN** the call fails with an error and nothing is recorded

### Requirement: Stool colour buttons
A baby with the diaper tracker SHALL have one button entity per active stool colour, with the attribute `stool_color` set to the colour's id. Pressing one SHALL set that colour on the baby's most recently recorded diaper change, provided that change is dirty or both and was recorded within the last 10 minutes. Otherwise the press SHALL fail with an error.

#### Scenario: Colour as a second tap
- **WHEN** the dirty diaper button is pressed and then the green colour button is pressed
- **THEN** one dirty diaper change with the colour green exists

#### Scenario: Too late
- **WHEN** a colour button is pressed 30 minutes after the last dirty diaper
- **THEN** the press fails with an error and no event changes

## MODIFIED Requirements

### Requirement: Stool type prompt
A baby with the diaper tracker SHALL have a binary sensor that is on while the most recently recorded diaper change is dirty or both, was recorded within the last 10 minutes, and has no stool type or no colour, so that a dashboard can show the stool type and colour buttons only then. Its attributes `needs_type` and `needs_color` SHALL say which of the two is missing.

#### Scenario: Prompt appears
- **WHEN** the dirty diaper button is pressed
- **THEN** the prompt sensor turns on with `needs_type` and `needs_color` true

#### Scenario: Prompt answered
- **WHEN** a stool type button and a colour button are pressed while the prompt sensor is on
- **THEN** the prompt sensor turns off

#### Scenario: Type only
- **WHEN** only a stool type button is pressed
- **THEN** the prompt sensor stays on with `needs_type` false and `needs_color` true, until a colour is set or 10 minutes pass

#### Scenario: Prompt ignored
- **WHEN** no stool type button is pressed for 10 minutes after a dirty diaper
- **THEN** the prompt sensor turns off and the diaper change keeps no stool type

#### Scenario: Wet diaper
- **WHEN** the wet diaper button is pressed
- **THEN** the prompt sensor stays off
