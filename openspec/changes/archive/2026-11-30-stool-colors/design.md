# Design

## Context

A diaper event stores its content in `kind` and the stool type in `data["stool"]`. Stool type buttons, the 10-minute prompt sensor and `async_set_stool` set the type after the fact. Medications live in the baby's options as a list of dicts with an id, a name and an `active` flag. Removed medications stay in the list, so the history keeps their names. The options flow has a menu for them. The sentence files get generated lists for babies and medications. The cards get babies, medications and entity ids from `baby_calendar/subscribe_babies`.

## Goals / Non-Goals

**Goals:**
- Record a stool colour as easily as the type, from the card and by voice.
- Let the family change the colour list without code: add, rename, change the swatch, remove.
- Keep old diapers readable after a colour is renamed or removed.

**Non-Goals:**
- Alerts on colours (the user declined).
- A list shared between babies. Each baby has its own list, kept where medications are kept.
- Statistics per colour.

## Decisions

### Colours as option entries, like medications
`options["stool_colors"]` is a list of `{id, name, swatch, active}`.
- **Defaults until edited:** while a baby has no such key, its list is the six defaults, named in Home Assistant's language. The first change in the options flow writes the whole list, so from then on it is the family's own. Setup writes nothing.
- **Rename:** changes the name. The diapers keep the id, so they show the new name.
- **Remove:** sets `active` to false. The colour is no longer offered, has no button and is not in the sentence files. Titles of old diapers still resolve its name.

The options flow menu "Stool colours" offers add, edit (name and swatch, with Home Assistant's colour selector) and remove.

- Alternative: a fixed list in code. Rejected by the user.

### The colour on the event
`data["color"]` holds the colour's id. Validation:
- on log and update, the colour must be an active colour of that baby;
- it is rejected on a wet diaper;
- correcting a diaper to wet removes both type and colour.

### Prompt sensor
The sensor is on while the latest diaper is dirty or both, recorded less than 10 minutes ago, and missing a type or a colour. Its attributes `needs_type` and `needs_color` tell the card which rows to show.

The card's close button hides the question on that device for that diaper only. It does not turn the sensor off for other devices.

### Colour buttons
There is one button per active colour, unique id `<baby_id>_stool_color_<id>`, with the attribute `stool_color` set to the id. It sets the colour with `async_set_stool_color`, which has the same rules as `async_set_stool` (latest dirty diaper, 10 minutes). The buttons follow options changes, as medication buttons do: the entry reloads.

### Voice
- **Generated list:** the sentence files get a `stool_color` list from every baby's active colour names, with accentless variants and `out` set to the name, then the file language's default names with `out` set to the id.
- **Ambiguous names:** two babies with the same colour name map to different ids, so the list carries the name and the handler resolves it within the baby, by name. A default name of the other language resolves by id.
- **Built-in sentences:** the diaper sentences take an optional `{stool_color}` after the type. `BabyCalendarSetStool` accepts the type, the colour or both, joined by "e" / "and".
- **Question:** "Como era o cocó? Por exemplo, mole e amarelo?" / "How was the poop? For example, soft and yellow?" It ends with "?" so agents that keep a conversation open after a question do so. It is asked only when the sentence gave neither the type nor the colour; a baby with no active colours gets the old type-only question.
- **LLM:** `color` takes a colour name and is matched without case or accents among the baby's active colours. An unknown name returns an error listing them. `set_stool` takes `stool` and/or `color`, at least one.

### Defaults

| id | en | pt | swatch |
|---|---|---|---|
| yellow | yellow | amarelo | #E0B000 |
| green | green | verde | #4F7F2A |
| brown | brown | castanho | #7A4A1E |
| black | black | preto | #222222 |
| red | red | vermelho | #B3261E |
| white | white | branco | #E8E4D8 |

Each default name is a single word, so it is easy to say. The family can rename them, to "mostarda" for example.

## Risks / Trade-offs

- [The card gets busier after a poop] → Both rows are optional, disappear when answered, can be closed, and show only during the 10-minute prompt.
- [Colour names in the sentence files are in one language] → The names are the family's own words, used for both languages. The question's example is fixed.
- [Renaming a colour changes old titles] → Intended: the colour is the same, only named differently.

## Migration Plan

After the upgrade, babies use the six default colours until the family edits the list. Existing diapers have no colour. Rollback: the previous version ignores `data["color"]` and the extra options key.
