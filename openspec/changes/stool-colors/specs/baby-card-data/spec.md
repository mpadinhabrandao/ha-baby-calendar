## MODIFIED Requirements

### Requirement: Baby description subscription
The integration SHALL offer a WebSocket subscription that sends, for every baby:
- its name, device id and enabled trackers;
- its active medications with their name and dose text;
- its active stool colours with their id, name and swatch;
- the entity id of each of its entities by purpose.

It SHALL send them again whenever a baby is added, removed or reconfigured.

#### Scenario: Medication added
- **WHEN** a card is subscribed and a medication is added to the baby
- **THEN** the card receives the baby again with the new medication and its entity ids

#### Scenario: Colour renamed
- **WHEN** a card is subscribed and a stool colour is renamed
- **THEN** the card receives the baby again with the new name

#### Scenario: Not an administrator
- **WHEN** a non-administrator user's card subscribes
- **THEN** it receives the babies, since logging is for every household member
