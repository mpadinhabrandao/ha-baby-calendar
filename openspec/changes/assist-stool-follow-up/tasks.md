# Tasks

## 1. Built-in agent

- [x] 1.1 Add the diaper phrasings and the stool answer sentences to `sentences/pt.yaml` and `en.yaml`; add `BabyCalendarSetStool` through `async_set_stool`, and the stool question at the end of the reply for a dirty or mixed diaper without a type
- [x] 1.2 Tests for the Asked and answered, Type said at once, Wet diaper, Too late and Fez um coco scenarios, the English phrasings, and that a single stool word does not take built-in sentences

## 2. LLM agents

- [x] 2.1 Add `baby_calendar__set_stool`, the `ask` flag in the diaper result, and the prompt line; a test for the LLM asks scenario; run the full `pytest` and `ruff check`

## 3. Documentation

- [x] 3.1 README: the new sentences and the stool question
- [x] 3.2 Run `openspec validate assist-stool-follow-up --strict`

## 4. Real instance

- [ ] 4.1 After the merge, install through the Marketplace and restart. For the Teste baby, through the Assist pipeline, say "o Teste fez um coco" and, in the same conversation, "mole". Check `processed_locally` and the stool type in `list_events`. Record whether `continue_conversation` is true after the first reply, through the built-in agent and through OpenAI.

## Workflow follow-up

- Archive the change with `openspec archive assist-stool-follow-up --yes`, in its own PR.
