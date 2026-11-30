## MODIFIED Requirements

### Requirement: Diapers card
The Diapers card SHALL offer wet, dirty and both. While the baby's stool type prompt is on, it SHALL ask, as optional, the stool type and the colour in separate rows, the colours showing their swatch. Each row SHALL disappear once answered. A close button SHALL hide the question on that device.

#### Scenario: Dirty diaper with its type
- **WHEN** the parent taps "Dirty" and then "Soft"
- **THEN** the diaper's stool type is soft and the type row disappears

#### Scenario: Colour
- **WHEN** the parent taps "Dirty", then "Soft", then the yellow chip
- **THEN** the diaper has the type soft and the colour yellow and the question disappears

#### Scenario: Closed
- **WHEN** the parent taps "Dirty" and then the close button
- **THEN** the question disappears on that device and the diaper keeps no type and no colour
