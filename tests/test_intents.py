"""Tests for the built-in agent's sentences and intents."""

from datetime import timedelta
from pathlib import Path

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant.components import conversation
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import Context, HomeAssistant
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed

from custom_components.baby_calendar import stool_colors
from custom_components.baby_calendar.data import async_get_store
from custom_components.baby_calendar.intents import parse_number
from custom_components.baby_calendar.services import now_ts
from custom_components.baby_calendar.voice import VoiceError

from .conftest import add_baby
from .test_diaper import value
from .test_medication import add_medication
from .test_stool_colors import edit_color


async def sentences_ready(hass: HomeAssistant) -> None:
    """Let the debounced sentence files be written and the agent reloaded."""
    async_fire_time_changed(hass, dt_util.utcnow() + timedelta(seconds=2))
    await hass.async_block_till_done()


@pytest.fixture
async def agent(hass: HomeAssistant) -> None:
    """Set up the built-in conversation agent, with an empty configuration.yaml."""
    Path(hass.config.path("configuration.yaml")).write_text("", encoding="utf-8")
    assert await async_setup_component(hass, "homeassistant", {})
    assert await async_setup_component(hass, "conversation", {})


async def baby(hass: HomeAssistant, name: str = "Alice", **kwargs) -> ConfigEntry:
    """Add a baby and wait for the sentences."""
    entry = await add_baby(hass, name, **kwargs)
    await sentences_ready(hass)
    return entry


async def say(hass: HomeAssistant, sentence: str, language: str = "pt") -> str:
    """Say a sentence to the built-in agent and return its spoken reply."""
    result = await conversation.async_converse(
        hass, sentence, None, Context(), language=language
    )
    return result.response.speech["plain"]["speech"]


async def events(hass: HomeAssistant, entry: ConfigEntry) -> list:
    """Return the baby's events, oldest first."""
    store = await async_get_store(hass)
    return store.list_events(entry.data["baby_id"], 0, now_ts() + 60)


# ----------------------------------------------------------- recording


@pytest.mark.usefixtures("agent")
async def test_bottle_in_portuguese(hass: HomeAssistant) -> None:
    """A bottle with its amount and content, now, with a spoken reply."""
    entry = await baby(hass)

    reply = await say(hass, "bebeu um biberão de 90 ml de leite artificial")

    [event] = await events(hass, entry)
    assert (event.tracker, event.amount, event.kind) == ("bottle", 90, "formula")
    assert reply.startswith("Registei Bottle 90 ml formula para Alice às ")


@pytest.mark.usefixtures("agent")
async def test_diaper_minutes_ago(hass: HomeAssistant) -> None:
    """Minutes ago sets the time."""
    entry = await baby(hass)

    await say(hass, "mudei uma fralda molhada há 10 minutos")

    [event] = await events(hass, entry)
    assert (event.tracker, event.kind) == ("diaper", "wet")
    assert abs(event.start_ts - (now_ts() - 600)) <= 2


@pytest.mark.usefixtures("agent")
@pytest.mark.parametrize("sentence", ["tem 37,2 graus", "a temperatura é 37.2"])
async def test_temperature(hass: HomeAssistant, sentence: str) -> None:
    """Decimals with a comma or a point."""
    entry = await baby(hass)
    await say(hass, sentence)
    [event] = await events(hass, entry)
    assert event.data.get("value", event.amount) == 37.2


@pytest.mark.usefixtures("agent")
async def test_weight_in_kilos(hass: HomeAssistant) -> None:
    """A weight in kilos is recorded in grams."""
    entry = await baby(hass)
    await say(hass, "pesa 4,2 quilos")
    [event] = await events(hass, entry)
    assert event.data.get("value", event.amount) == 4200


@pytest.mark.usefixtures("agent")
async def test_sleep_in_english(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Fell asleep starts the timer, woke up stops it."""
    entry = await baby(hass)

    await say(hass, "Alice fell asleep", "en")
    assert value(hass, entry, "switch", "sleep_timer") == "on"
    freezer.tick(timedelta(minutes=40))
    reply = await say(hass, "Alice woke up", "en")

    assert value(hass, entry, "switch", "sleep_timer") == "off"
    assert reply.startswith("Recorded Sleep 40 min for Alice, from ")


@pytest.mark.usefixtures("agent")
async def test_breastfeeding(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Start and stop the breastfeeding timer, with a side."""
    entry = await baby(hass)
    await say(hass, "começa a mama esquerda")
    freezer.tick(timedelta(minutes=12))
    await say(hass, "acabou a mama")
    [event] = await events(hass, entry)
    assert (event.tracker, event.kind) == ("breastfeeding", "left")
    assert event.end_ts - event.start_ts == 12 * 60


@pytest.mark.usefixtures("agent")
async def test_dose_by_name(hass: HomeAssistant) -> None:
    """A dose of a medication named in the sentence."""
    entry = await baby(hass)
    await add_medication(hass, entry, name="Vitamina D")
    await sentences_ready(hass)

    await say(hass, "dei a vitamina D")

    [event] = await events(hass, entry)
    assert event.tracker == "medication"


@pytest.mark.usefixtures("agent")
async def test_named_baby(hass: HomeAssistant) -> None:
    """With two babies the sentence names one."""
    await baby(hass, "Alice")
    bruno = await baby(hass, "Bruno")

    await say(hass, "o Bruno adormeceu")

    assert value(hass, bruno, "switch", "sleep_timer") == "on"


# --------------------------------------------------------------- replies


@pytest.mark.usefixtures("agent")
async def test_two_babies_unnamed(hass: HomeAssistant) -> None:
    """Without a name and with two babies, the reply asks which."""
    alice = await baby(hass, "Alice")
    await baby(hass, "Bruno")

    reply = await say(hass, "mudei uma fralda suja")

    assert "Alice" in reply
    assert "Bruno" in reply
    assert await events(hass, alice) == []


@pytest.mark.usefixtures("agent")
async def test_tracker_not_enabled(hass: HomeAssistant) -> None:
    """A tracker the baby does not have is refused with a reply."""
    entry = await baby(hass, trackers=["diaper"])
    reply = await say(hass, "comeu sólidos")
    assert reply == "O registo de sólidos não está ativo para Alice."
    assert await events(hass, entry) == []


@pytest.mark.usefixtures("agent")
async def test_built_in_sentences_still_work(hass: HomeAssistant) -> None:
    """A built-in sentence is not taken by ours."""
    await baby(hass)
    result = await conversation.async_converse(
        hass, "que horas são", None, Context(), language="pt"
    )
    assert result.response.intent is not None
    assert not result.response.intent.intent_type.startswith("BabyCalendar")


# ------------------------------------------------------------------ undo


@pytest.mark.usefixtures("agent")
async def test_undo(hass: HomeAssistant) -> None:
    """Undo deletes the last voice entry."""
    entry = await baby(hass)
    await say(hass, "bebeu 60 ml")

    reply = await say(hass, "desfaz o último registo")

    assert await events(hass, entry) == []
    assert reply.startswith("Apaguei Bottle 60 ml de Alice")


@pytest.mark.usefixtures("agent")
async def test_undo_too_late(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """A voice entry older than 10 minutes is not undone."""
    entry = await baby(hass)
    await say(hass, "bebeu 60 ml")
    freezer.tick(timedelta(minutes=30))

    reply = await say(hass, "desfaz o último registo")

    assert len(await events(hass, entry)) == 1
    assert reply == "Não há nenhum registo recente para desfazer."


def test_parse_number() -> None:
    """Digits with a comma or a point, and nothing else."""
    assert parse_number("37,2", "pt") == 37.2
    assert parse_number("37.2", "en") == 37.2
    assert parse_number("37 vírgula 2", "pt") == 37.2
    assert parse_number(90, "pt") == 90
    with pytest.raises(VoiceError):
        parse_number("muito", "pt")


@pytest.mark.usefixtures("agent")
@pytest.mark.parametrize(
    ("sentence", "language"),
    [
        ("She drank 90 ml of formula", "en"),
        ("Changed a wet diaper", "en"),
        ("I pumped 80 ml from the left side", "en"),
        ("Weighs 4.2 kilos", "en"),
        ("Is 52 cm long", "en"),
        ("Ate solids", "en"),
        ("ela bebeu 60 ml", "pt"),
        ("fralda suja mole", "pt"),
        ("tirei 80 ml de leite do lado esquerdo", "pt"),
        ("pesa 4200 gramas", "pt"),
        ("mede 52 centímetros", "pt"),
        ("comeu sólidos", "pt"),
    ],
)
async def test_readme_sentences(
    hass: HomeAssistant, sentence: str, language: str
) -> None:
    """The README's example sentences each record an entry."""
    entry = await baby(hass)
    await say(hass, sentence, language)
    assert len(await events(hass, entry)) == 1


@pytest.mark.usefixtures("agent")
@pytest.mark.parametrize(
    ("start", "stop", "language"),
    [
        ("comecei a dar de mamar na direita", "parei de dar de mamar", "pt"),
        ("estou a dar de mamar", "terminei de dar de mamar", "pt"),
        ("a dar de mamar na esquerda", "já mamou", "pt"),
        ("começa a mama", "parei a mamada", "pt"),
        ("I started feeding on the left side", "stopped feeding", "en"),
        ("feeding on the right", "done feeding", "en"),
        ("started feeding", "finished feeding", "en"),
    ],
)
async def test_timer_phrasings(
    hass: HomeAssistant,
    freezer: FrozenDateTimeFactory,
    start: str,
    stop: str,
    language: str,
) -> None:
    """Common ways of saying a feed started and stopped."""
    entry = await baby(hass)

    await say(hass, start, language)
    assert value(hass, entry, "switch", "breastfeeding_timer") == "on"
    freezer.tick(timedelta(minutes=30))
    await say(hass, stop, language)

    assert value(hass, entry, "switch", "breastfeeding_timer") == "off"
    [event] = await events(hass, entry)
    assert event.end_ts - event.start_ts == 30 * 60


@pytest.mark.usefixtures("agent")
async def test_side_from_phrasing(hass: HomeAssistant) -> None:
    """The side said is the side recorded."""
    entry = await baby(hass)
    await say(hass, "comecei a dar de mamar na direita")
    [event] = await events(hass, entry)
    assert event.kind == "right"


@pytest.mark.usefixtures("agent")
async def test_stopped_timer_reply(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """A stopped timer's reply says from when to when."""
    freezer.move_to(dt_util.as_utc(dt_util.now().replace(hour=23, minute=24, second=0)))
    await baby(hass)
    await say(hass, "comecei a dar de mamar na direita")
    freezer.tick(timedelta(minutes=30))

    reply = await say(hass, "parei de dar de mamar")

    assert reply.endswith(", das 23:24 às 23:54.")


@pytest.mark.usefixtures("agent")
@pytest.mark.parametrize(
    "sentence", ["acorda", "que horas são", "liga a luz da cozinha"]
)
async def test_timer_phrasings_leave_built_ins(
    hass: HomeAssistant, sentence: str
) -> None:
    """Our phrasings do not take built-in sentences."""
    entry = await baby(hass)
    result = await conversation.async_converse(
        hass, sentence, None, Context(), language="pt"
    )
    intent = result.response.intent
    assert intent is None or not intent.intent_type.startswith("BabyCalendar")
    assert await events(hass, entry) == []


# ------------------------------------------------------------- questions


def at(hour: int, minute: int = 0, days: int = 0):
    """Return today's local time, as UTC, for the freezer."""
    local = dt_util.now().replace(hour=hour, minute=minute, second=0, microsecond=0)
    return dt_util.as_utc(local + timedelta(days=days))


@pytest.mark.usefixtures("agent")
async def test_last_side(hass: HomeAssistant, freezer: FrozenDateTimeFactory) -> None:
    """Qual foi o último lado."""
    freezer.move_to(at(21, 30))
    await baby(hass)
    await say(hass, "comecei a dar de mamar na direita")
    freezer.move_to(at(21, 45))
    await say(hass, "parei de dar de mamar")
    freezer.move_to(at(23, 40))

    reply = await say(hass, "qual foi o último lado?")

    assert reply == "A última mamada foi à direita, às 21:30, há 2 horas e 10 minutos."


@pytest.mark.usefixtures("agent")
async def test_diapers_today(hass: HomeAssistant) -> None:
    """Quantas fraldas hoje."""
    await baby(hass)
    for _ in range(5):
        await say(hass, "mudei uma fralda molhada")
    assert await say(hass, "quantas fraldas hoje?") == "5 fraldas hoje."
    assert await say(hass, "how many diapers today", "en") == "5 diapers today."


@pytest.mark.usefixtures("agent")
async def test_sleeping_for(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Há quanto tempo está a dormir."""
    freezer.move_to(at(14, 0))
    await baby(hass)
    await say(hass, "adormeceu")
    freezer.move_to(at(14, 40))

    reply = await say(hass, "há quanto tempo está a dormir?")

    assert reply == "A dormir há 40 minutos, desde as 14:00."


@pytest.mark.usefixtures("agent")
async def test_medication_given(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Já deu a vitamina D, and the next dose."""
    freezer.move_to(at(9, 35))
    entry = await baby(hass)
    await add_medication(
        hass, entry, name="Vitamina D", schedule_type="times", times="09:30"
    )
    await sentences_ready(hass)
    await say(hass, "dei a vitamina D")

    reply = await say(hass, "já deu a vitamina D?")

    assert reply == "Sim, Vitamina D foi dado às 09:35. A próxima é amanhã às 09:30."


@pytest.mark.usefixtures("agent")
async def test_no_entries_yet(hass: HomeAssistant) -> None:
    """Quando foi o último sono, without any."""
    await baby(hass)
    assert await say(hass, "quando foi o último sono?") == (
        "Ainda não há registos de sono."
    )


@pytest.mark.usefixtures("agent")
async def test_question_tracker_off(hass: HomeAssistant) -> None:
    """A question about a tracker the baby does not have."""
    await baby(hass, trackers=["diaper"])
    assert await say(hass, "quantas mamadas hoje?") == (
        "O registo de mama não está ativo para Alice."
    )


@pytest.mark.usefixtures("agent")
@pytest.mark.parametrize(
    ("sentence", "language", "start"),
    [
        ("quando foi a última fralda", "pt", "Fralda com xixi, às "),
        ("há quanto tempo mudei a fralda", "pt", "Há "),
        ("quanto bebeu hoje", "pt", "0 ml hoje, em 0 biberões."),
        ("quanto pesa", "pt", "Ainda não há registos de peso."),
        ("when was the last diaper", "en", "Wet diaper, at "),
        ("how long ago was the last diaper change", "en", "less than a minute ago"),
        ("which side was last", "en", "There are no breastfeeding entries yet."),
        ("how long has the baby been sleeping", "en", "There is no sleep running."),
        ("how much did she drink today", "en", "0 ml today, in 0 bottles."),
        ("what was the last temperature", "en", "There are no temperature entries"),
    ],
)
async def test_questions(
    hass: HomeAssistant, sentence: str, language: str, start: str
) -> None:
    """A question per intent in both languages."""
    hass.config.language = language
    await baby(hass)
    await say(hass, "mudei uma fralda molhada")
    assert (await say(hass, sentence, language)).startswith(start)


@pytest.mark.usefixtures("agent")
@pytest.mark.parametrize("sentence", ["qual é a temperatura da sala", "que horas são"])
async def test_questions_leave_built_ins(hass: HomeAssistant, sentence: str) -> None:
    """Built-in questions are not answered by Baby Calendar."""
    await baby(hass)
    result = await conversation.async_converse(
        hass, sentence, None, Context(), language="pt"
    )
    intent = result.response.intent
    assert intent is None or not intent.intent_type.startswith("BabyCalendar")


# ----------------------------------------------------------------- stool


async def converse(
    hass: HomeAssistant,
    sentence: str,
    conversation_id: str | None = None,
    language: str = "pt",
):
    """Say a sentence in a conversation and return the result."""
    return await conversation.async_converse(
        hass, sentence, conversation_id, Context(), language=language
    )


@pytest.mark.usefixtures("agent")
async def test_stool_asked_and_answered(hass: HomeAssistant) -> None:
    """Fez um coco asks the type and colour, and mole sets the type."""
    hass.config.language = "pt"
    entry = await baby(hass, "Duarte")

    first = await converse(hass, "o Duarte fez um coco")
    assert first.response.speech["plain"]["speech"].endswith(
        "Como era o cocó? Por exemplo, mole e amarelo?"
    )
    second = await converse(hass, "mole", first.conversation_id)

    assert second.response.speech["plain"]["speech"] == "Cocó mole registado."
    [event] = await events(hass, entry)
    assert (event.kind, event.data.get("stool")) == ("dirty", "soft")


@pytest.mark.usefixtures("agent")
async def test_stool_said_at_once(hass: HomeAssistant) -> None:
    """Fez um cocó mole records the type and does not ask."""
    entry = await baby(hass)
    result = await converse(hass, "fez um cocó mole")
    assert not result.response.speech["plain"]["speech"].endswith("?")
    [event] = await events(hass, entry)
    assert event.data.get("stool") == "soft"


@pytest.mark.usefixtures("agent")
async def test_wet_does_not_ask(hass: HomeAssistant) -> None:
    """A wet diaper does not ask about the stool."""
    await baby(hass)
    result = await converse(hass, "mudei uma fralda molhada")
    assert not result.response.speech["plain"]["speech"].endswith("?")


@pytest.mark.usefixtures("agent")
async def test_stool_too_late(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """A stool type 20 minutes later is refused with the reason."""
    hass.config.language = "pt"
    entry = await baby(hass)
    await say(hass, "fez cocó")
    freezer.tick(timedelta(minutes=20))

    reply = await say(hass, "mole")

    [event] = await events(hass, entry)
    assert not event.data.get("stool")
    assert reply
    assert reply != "Cocó mole registado."


@pytest.mark.usefixtures("agent")
@pytest.mark.parametrize(
    "sentence", ["o Duarte fez um coco", "fez xixi e cocó", "fez um cocó", "fez coco"]
)
async def test_poop_phrasings(hass: HomeAssistant, sentence: str) -> None:
    """Dirty diapers said with an article or without accents."""
    entry = await baby(hass, "Duarte")
    await say(hass, sentence)
    [event] = await events(hass, entry)
    assert event.kind in ("dirty", "both")


@pytest.mark.usefixtures("agent")
@pytest.mark.parametrize(
    ("sentence", "kind"),
    [("the baby pooped", "dirty"), ("Alice did a poop", "dirty"), ("she peed", "wet")],
)
async def test_english_diaper_phrasings(
    hass: HomeAssistant, sentence: str, kind: str
) -> None:
    """English diaper phrasings, and runny as an answer."""
    entry = await baby(hass)
    first = await converse(hass, sentence, language="en")
    [event] = await events(hass, entry)
    assert event.kind == kind
    if kind == "dirty":
        assert first.response.speech["plain"]["speech"].endswith("?")
        await converse(hass, "it was runny", first.conversation_id, "en")
        [event] = await events(hass, entry)
        assert event.data.get("stool") == "soft"


@pytest.mark.usefixtures("agent")
@pytest.mark.parametrize("sentence", ["normal", "mole"])
async def test_stool_word_without_diaper(hass: HomeAssistant, sentence: str) -> None:
    """A stool word with no recent dirty diaper records nothing."""
    entry = await baby(hass)
    reply = await say(hass, sentence)
    assert reply
    assert await events(hass, entry) == []


# ------------------------------------------------------------ stool colours


async def pt_baby(hass: HomeAssistant, name: str = "Duarte") -> ConfigEntry:
    """Add a baby on a Portuguese instance."""
    hass.config.language = "pt"
    return await baby(hass, name)


@pytest.mark.usefixtures("agent")
async def test_colour_in_the_sentence(hass: HomeAssistant) -> None:
    """Fez um cocó mole e amarelo records both and does not ask."""
    entry = await pt_baby(hass)
    reply = await say(hass, "o Duarte fez um cocó mole e amarelo")
    assert not reply.endswith("?"), reply
    assert "mole, amarelo" in reply
    [event] = await events(hass, entry)
    assert event.data == {"stool": "soft", "color": "yellow"}


@pytest.mark.usefixtures("agent")
async def test_colour_alone_in_the_sentence(hass: HomeAssistant) -> None:
    """A colour without a type is recorded and does not ask."""
    entry = await pt_baby(hass)
    reply = await say(hass, "fez um cocó verde")
    assert not reply.endswith("?"), reply
    [event] = await events(hass, entry)
    assert event.data == {"color": "green"}


@pytest.mark.usefixtures("agent")
async def test_colour_as_the_answer(hass: HomeAssistant) -> None:
    """Fez um coco, then verde, sets the colour and asks nothing more."""
    entry = await pt_baby(hass)
    first = await converse(hass, "fez um coco")
    second = await converse(hass, "verde", first.conversation_id)

    assert second.response.speech["plain"]["speech"] == "Cocó verde registado."
    [event] = await events(hass, entry)
    assert event.data == {"color": "green"}


@pytest.mark.usefixtures("agent")
async def test_both_in_the_answer(hass: HomeAssistant) -> None:
    """Fez cocó, then mole e amarelo, sets both."""
    entry = await pt_baby(hass)
    first = await converse(hass, "fez cocó")
    second = await converse(hass, "mole e amarelo", first.conversation_id)

    assert second.response.speech["plain"]["speech"] == "Cocó mole e amarelo registado."
    [event] = await events(hass, entry)
    assert event.data == {"stool": "soft", "color": "yellow"}


@pytest.mark.usefixtures("agent")
async def test_renamed_colour_by_voice(hass: HomeAssistant) -> None:
    """A renamed colour is understood by its new name."""
    entry = await pt_baby(hass)
    await edit_color(hass, entry, "amarelo", name="mostarda", swatch=[200, 160, 0])
    await sentences_ready(hass)

    await say(hass, "fez um cocó mostarda")

    [event] = await events(hass, entry)
    assert event.data == {"color": "yellow"}


@pytest.mark.usefixtures("agent")
async def test_colour_in_english(hass: HomeAssistant) -> None:
    """English sentences take a colour too."""
    entry = await baby(hass)
    reply = await say(hass, "Alice pooped soft and green", language="en")
    assert not reply.endswith("?"), reply
    second = await say(hass, "it was yellow", language="en")
    assert second == "Stool yellow recorded."
    [event] = await events(hass, entry)
    assert event.data == {"stool": "soft", "color": "yellow"}


@pytest.mark.usefixtures("agent")
async def test_no_colours_asks_the_type_only(hass: HomeAssistant) -> None:
    """With every colour removed, the question asks the type only."""
    entry = await pt_baby(hass)
    hass.config_entries.async_update_entry(
        entry,
        options={
            **entry.options,
            "stool_colors": [
                {**c, "active": False}
                for c in stool_colors.colors(dict(entry.options), "pt")
            ],
        },
    )
    await hass.async_block_till_done()
    reply = await say(hass, "fez um cocó")
    assert reply.endswith("Como era o cocó: normal, mole, duro ou com diarreia?")


@pytest.mark.usefixtures("agent")
async def test_regional_variant_gets_new_names(hass: HomeAssistant) -> None:
    """A rename reaches a regional variant the agent already loaded, like pt-PT."""
    entry = await pt_baby(hass)
    await say(hass, "fez um cocó verde", language="pt-PT")
    await edit_color(hass, entry, "amarelo", name="mostarda", swatch=[200, 160, 0])
    await sentences_ready(hass)

    await say(hass, "fez um cocó mostarda", language="pt-PT")

    assert [event.data for event in await events(hass, entry)] == [
        {"color": "green"},
        {"color": "yellow"},
    ]


@pytest.mark.usefixtures("agent")
async def test_old_name_of_a_renamed_colour(hass: HomeAssistant) -> None:
    """After amarelo becomes mostarda, neither amarelo nor yellow is accepted."""
    entry = await pt_baby(hass)
    assert await say(hass, "Duarte pooped yellow", language="en")
    await edit_color(hass, entry, "amarelo", name="mostarda", swatch=[200, 160, 0])
    await sentences_ready(hass)

    await say(hass, "fez um cocó amarelo")
    await say(hass, "Duarte pooped yellow", language="en")

    assert [event.data for event in await events(hass, entry)] == [{"color": "yellow"}]


@pytest.mark.usefixtures("agent")
async def test_baby_took_the_medication(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """O Duarte tomou o fenobarbital logs a dose; já tomou asks about it."""
    freezer.move_to(at(18, 2))
    entry = await baby(hass, "Duarte")
    await add_medication(
        hass, entry, name="Fenobarbital", schedule_type="times", times="18:00"
    )
    await sentences_ready(hass)

    await say(hass, "o Duarte tomou o fenobarbital")
    reply = await say(hass, "o Duarte já tomou o fenobarbital?")

    assert [event.tracker for event in await events(hass, entry)] == ["medication"]
    assert reply.startswith("Sim, Fenobarbital foi dado às 18:02.")


@pytest.mark.usefixtures("agent")
async def test_baby_took_the_medication_in_english(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Duarte took the vitamin D logs a dose; has he had it asks."""
    freezer.move_to(at(9, 35))
    entry = await baby(hass, "Duarte")
    await add_medication(
        hass, entry, name="Vitamin D", schedule_type="times", times="09:30"
    )
    await sentences_ready(hass)

    await say(hass, "Duarte took the vitamin D", language="en")
    reply = await say(hass, "has Duarte had the vitamin D today", language="en")

    assert [event.tracker for event in await events(hass, entry)] == ["medication"]
    assert reply.startswith("Yes"), reply
