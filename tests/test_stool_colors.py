"""Tests for stool colours: the list in the options, the field, buttons and titles."""

from typing import Any

import pytest
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.util import dt as dt_util

from custom_components.baby_calendar import stool_colors
from custom_components.baby_calendar.trackers import TRACKERS

from .conftest import add_baby
from .test_diaper import eid, frozen, log, press, prompt_needs, stored  # noqa: F401
from .test_medication import options_step
from .test_services import call


async def pt_baby(hass: HomeAssistant) -> ConfigEntry:
    """Add a baby on a Portuguese instance."""
    hass.config.language = "pt"
    return await add_baby(hass)


def names(entry: ConfigEntry, hass: HomeAssistant) -> list[str]:
    """Return the colours a baby is offered, by name."""
    return [
        c["name"]
        for c in stool_colors.active(dict(entry.options), hass.config.language)
    ]


def color_id(entry: ConfigEntry, hass: HomeAssistant, name: str) -> str:
    """Return a colour's id by its name."""
    return next(
        c["id"]
        for c in stool_colors.colors(dict(entry.options), hass.config.language)
        if c["name"] == name
    )


async def edit_color(
    hass: HomeAssistant, entry: ConfigEntry, current: str, **fields: Any
) -> dict[str, Any]:
    """Pick a colour by name and change it."""
    result = await options_step(hass, entry, "stool_colors", "pick_stool_color")
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], {"id": color_id(entry, hass, current), "action": "edit"}
    )
    assert result["step_id"] == "stool_color"
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], fields
    )
    await hass.async_block_till_done()
    return result


async def remove_color(hass: HomeAssistant, entry: ConfigEntry, name: str) -> None:
    """Pick a colour by name and remove it."""
    result = await options_step(hass, entry, "stool_colors", "pick_stool_color")
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], {"id": color_id(entry, hass, name), "action": "remove"}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()


async def add_color(
    hass: HomeAssistant, entry: ConfigEntry, **fields: Any
) -> dict[str, Any]:
    """Fill the add colour form."""
    result = await options_step(hass, entry, "stool_colors", "add_stool_color")
    assert result["step_id"] == "stool_color"
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], fields
    )
    await hass.async_block_till_done()
    return result


def title(hass: HomeAssistant, event) -> str:
    """Return a diaper's calendar title."""
    return TRACKERS["diaper"].summary(
        event, hass.config.language, int(dt_util.utcnow().timestamp())
    )


# ------------------------------------------------------------------ the list


async def test_defaults(hass: HomeAssistant) -> None:
    """A baby on a Portuguese instance starts with six colours in Portuguese."""
    entry = await pt_baby(hass)
    assert names(entry, hass) == [
        "amarelo",
        "verde",
        "castanho",
        "preto",
        "vermelho",
        "branco",
    ]
    assert eid(hass, entry, "button", "stool_color_yellow") is not None


async def test_defaults_in_english(hass: HomeAssistant) -> None:
    """On an English instance the defaults are in English."""
    entry = await add_baby(hass)
    assert names(entry, hass)[:2] == ["yellow", "green"]


async def test_renamed(hass: HomeAssistant) -> None:
    """A renamed colour shows its new name on earlier diapers."""
    entry = await pt_baby(hass)
    event_id = await log(hass, entry, content="dirty", stool="soft", color="amarelo")

    result = await edit_color(
        hass, entry, "amarelo", name="mostarda", swatch=[200, 160, 0]
    )

    assert result["type"] is FlowResultType.CREATE_ENTRY
    yellow = next(c for c in entry.options["stool_colors"] if c["id"] == "yellow")
    assert (yellow["name"], yellow["swatch"]) == ("mostarda", "#C8A000")
    assert (
        title(hass, await stored(hass, event_id))
        == "💩 Fralda com cocó (mole, mostarda)"
    )


async def test_removed(hass: HomeAssistant) -> None:
    """A removed colour is no longer offered but stays on earlier diapers."""
    entry = await pt_baby(hass)
    event_id = await log(hass, entry, content="dirty", color="branco")

    await remove_color(hass, entry, "branco")

    assert "branco" not in names(entry, hass)
    assert eid(hass, entry, "button", "stool_color_white") is None
    assert title(hass, await stored(hass, event_id)) == "💩 Fralda com cocó (branco)"
    with pytest.raises(ServiceValidationError) as err:
        await log(hass, entry, content="dirty", color="branco")
    assert err.value.translation_key == "unknown_stool_color"


async def test_added(hass: HomeAssistant) -> None:
    """An added colour gets a button and can be logged by name."""
    entry = await pt_baby(hass)

    await add_color(hass, entry, name="Laranja", swatch=[230, 120, 20])

    added = entry.options["stool_colors"][-1]
    assert (added["name"], added["swatch"], added["active"]) == (
        "Laranja",
        "#E67814",
        True,
    )
    assert eid(hass, entry, "button", f"stool_color_{added['id']}") is not None
    event_id = await log(hass, entry, content="dirty", color="laranja")
    assert (await stored(hass, event_id)).data == {"color": added["id"]}


async def test_duplicate_name(hass: HomeAssistant) -> None:
    """A colour cannot take the name of another active colour."""
    entry = await pt_baby(hass)
    result = await add_color(hass, entry, name="Verde", swatch=[0, 128, 0])
    assert result["errors"] == {"name": "color_in_use"}


async def test_removed_colour_added_again(hass: HomeAssistant) -> None:
    """Adding a removed colour's name brings it back under the same id."""
    entry = await pt_baby(hass)
    await remove_color(hass, entry, "branco")

    await add_color(hass, entry, name="Branco", swatch=[240, 240, 240])

    white = [c for c in entry.options["stool_colors"] if c["name"] == "Branco"]
    assert [(c["id"], c["active"]) for c in white] == [("white", True)]


async def test_menu_needs_the_diaper_tracker(hass: HomeAssistant) -> None:
    """Without the diaper tracker there is no colour menu."""
    entry = await add_baby(hass, trackers=["bottle"])
    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert "stool_colors" not in result["menu_options"]


# ------------------------------------------------------------------ the field


async def test_dirty_with_colour(hass: HomeAssistant) -> None:
    """A dirty change carries its colour, by name or by id."""
    entry = await pt_baby(hass)
    by_name = await log(hass, entry, content="dirty", stool="soft", color="Amarelo")
    by_id = await log(hass, entry, content="both", color="green")

    assert (await stored(hass, by_name)).data == {"stool": "soft", "color": "yellow"}
    assert (await stored(hass, by_id)).data == {"color": "green"}


async def test_colour_on_a_wet_diaper(hass: HomeAssistant) -> None:
    """A colour on a wet diaper is refused."""
    entry = await pt_baby(hass)
    with pytest.raises(ServiceValidationError) as err:
        await log(hass, entry, content="wet", color="verde")
    assert err.value.translation_key == "color_on_wet"


async def test_unknown_colour(hass: HomeAssistant) -> None:
    """A colour the baby does not have is refused."""
    entry = await pt_baby(hass)
    with pytest.raises(ServiceValidationError) as err:
        await log(hass, entry, content="dirty", color="azul")
    assert err.value.translation_key == "unknown_stool_color"


async def test_corrected_to_wet(hass: HomeAssistant) -> None:
    """Correcting a dirty change to wet drops its colour."""
    entry = await pt_baby(hass)
    event_id = await log(hass, entry, content="dirty", stool="soft", color="verde")

    await call(
        hass, "update_event", {"event_id": event_id, "fields": {"content": "wet"}}
    )

    assert (await stored(hass, event_id)).data == {}


async def test_colour_corrected(hass: HomeAssistant) -> None:
    """A colour can be corrected or cleared with update_event."""
    entry = await pt_baby(hass)
    event_id = await log(hass, entry, content="dirty", color="verde")

    await call(
        hass, "update_event", {"event_id": event_id, "fields": {"color": "preto"}}
    )
    assert (await stored(hass, event_id)).data == {"color": "black"}

    await call(hass, "update_event", {"event_id": event_id, "fields": {"color": None}})
    assert (await stored(hass, event_id)).data == {}


async def test_title_in_english(hass: HomeAssistant) -> None:
    """The title shows the type and the colour."""
    entry = await add_baby(hass)
    event_id = await log(hass, entry, content="dirty", stool="soft", color="yellow")
    assert title(hass, await stored(hass, event_id)) == "💩 Dirty diaper (soft, yellow)"


# ------------------------------------------------------------------ buttons


async def test_colour_button(hass: HomeAssistant) -> None:
    """A colour button sets the colour of the latest dirty diaper."""
    entry = await pt_baby(hass)
    await press(hass, entry, "diaper_dirty")
    await press(hass, entry, "stool_color_green")

    event = entry.runtime_data.coordinator.data["diaper"]["diaper_last"]
    assert event.data == {"color": "green"}
    state = hass.states.get(eid(hass, entry, "button", "stool_color_green"))
    assert state.attributes["stool_color"] == "green"
    assert state.attributes["swatch"] == "#4F7F2A"
    assert state.attributes["friendly_name"].endswith("Cocó verde")


async def test_colour_button_after_a_wet_diaper(hass: HomeAssistant) -> None:
    """A colour button after a wet diaper changes nothing."""
    entry = await pt_baby(hass)
    await press(hass, entry, "diaper_wet")
    with pytest.raises(HomeAssistantError) as err:
        await press(hass, entry, "stool_color_green")
    assert err.value.translation_key == "stool_not_dirty"


async def test_prompt_needs_only_the_colour(hass: HomeAssistant) -> None:
    """A dirty diaper logged with its type still asks for the colour."""
    entry = await pt_baby(hass)
    await log(hass, entry, content="dirty", stool="soft")
    assert prompt_needs(hass, entry) == (False, True)

    await press(hass, entry, "stool_color_brown")
    assert hass.states.get(eid(hass, entry, "binary_sensor", "stool_prompt")).state == (
        "off"
    )


async def test_service_keeps_ids_after_a_rename(hass: HomeAssistant) -> None:
    """The id list_events returns still works in update_event after a rename."""
    entry = await add_baby(hass)
    event_id = await log(hass, entry, content="dirty")
    await edit_color(hass, entry, "yellow", name="mustard", swatch=[200, 160, 0])

    await call(
        hass, "update_event", {"event_id": event_id, "fields": {"color": "yellow"}}
    )

    assert (await stored(hass, event_id)).data == {"color": "yellow"}
