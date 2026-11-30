"""Each baby's list of stool colours.

The list lives in the baby's options under "stool_colors", as dicts with an
id, a name, a swatch and an "active" flag; removed colours stay inactive so
old diapers keep their name. Until the family edits it, a baby uses the
default list in Home Assistant's language.

Diaper titles and checks run without a config entry at hand, so the loaded
babies' lists are also kept here by baby id.
"""

import unicodedata
import uuid
from typing import Any, Final

CONF_STOOL_COLORS: Final = "stool_colors"
COLOR_ID: Final = "id"
COLOR_NAME: Final = "name"
COLOR_SWATCH: Final = "swatch"
COLOR_ACTIVE: Final = "active"
# Unique id suffix of a colour's button: "<baby_id>_stool_color_<id>".
STOOL_COLOR_KEY_PREFIX: Final = "stool_color_"

# id, swatch, and the name in each language.
DEFAULTS: Final[tuple[tuple[str, str, dict[str, str]], ...]] = (
    ("yellow", "#E0B000", {"en": "yellow", "pt": "amarelo"}),
    ("green", "#4F7F2A", {"en": "green", "pt": "verde"}),
    ("brown", "#7A4A1E", {"en": "brown", "pt": "castanho"}),
    ("black", "#222222", {"en": "black", "pt": "preto"}),
    ("red", "#B3261E", {"en": "red", "pt": "vermelho"}),
    ("white", "#E8E4D8", {"en": "white", "pt": "branco"}),
)

_BY_BABY: dict[str, list[dict[str, Any]]] = {}


def default_colors(language: str | None) -> list[dict[str, Any]]:
    """Return the default colours, named in a language or in English."""
    base = (language or "en").split("-")[0].lower()
    return [
        {
            COLOR_ID: color_id,
            COLOR_NAME: names.get(base, names["en"]),
            COLOR_SWATCH: swatch,
            COLOR_ACTIVE: True,
        }
        for color_id, swatch, names in DEFAULTS
    ]


def colors(options: dict[str, Any], language: str | None) -> list[dict[str, Any]]:
    """Return a baby's colours, active and removed, or the defaults."""
    stored = options.get(CONF_STOOL_COLORS)
    if stored is None:
        return default_colors(language)
    return [dict(color) for color in stored]


def active(options: dict[str, Any], language: str | None) -> list[dict[str, Any]]:
    """Return the colours a baby is offered."""
    return [
        color for color in colors(options, language) if color.get(COLOR_ACTIVE, True)
    ]


def new_color(name: str, swatch: str) -> dict[str, Any]:
    """Return a colour added by the family."""
    return {
        COLOR_ID: uuid.uuid4().hex[:8],
        COLOR_NAME: name.strip(),
        COLOR_SWATCH: swatch,
        COLOR_ACTIVE: True,
    }


def register(baby_id: str, baby_colors: list[dict[str, Any]]) -> None:
    """Keep a loaded baby's colours for titles and checks."""
    _BY_BABY[baby_id] = baby_colors


def forget(baby_id: str) -> None:
    """Drop an unloaded baby's colours."""
    _BY_BABY.pop(baby_id, None)


def color_name(baby_id: str, color_id: str) -> str:
    """Return a colour's current name, also for a removed colour."""
    for color in _BY_BABY.get(baby_id, ()):
        if color[COLOR_ID] == color_id:
            return color[COLOR_NAME]
    for default_id, _, names in DEFAULTS:
        if default_id == color_id:
            return names["en"]
    return color_id


def is_active(baby_id: str, color_id: str) -> bool:
    """Return whether a colour is one a baby is offered."""
    return any(
        color[COLOR_ID] == color_id and color.get(COLOR_ACTIVE, True)
        for color in _BY_BABY.get(baby_id, ())
    )


def find_by_name(baby_id: str, name: str) -> dict[str, Any] | None:
    """Return a baby's active colour by name, ignoring case and accents.

    A default colour the family has not renamed also answers to its default
    name in the other languages, such as "yellow" for "amarelo".
    """
    wanted = plain(name)
    for color in _BY_BABY.get(baby_id, ()):
        if color.get(COLOR_ACTIVE, True) and wanted in {
            plain(spoken) for spoken in spoken_names(color)
        }:
            return color
    return None


def spoken_names(color: dict[str, Any], language: str | None = None) -> list[str]:
    """Return the names a colour answers to: its own, then its default ones.

    With a language, only that language's default name is added.
    """
    names = [color[COLOR_NAME]]
    defaults = next(
        (names for default_id, _, names in DEFAULTS if default_id == color[COLOR_ID]),
        None,
    )
    if defaults is None or plain(color[COLOR_NAME]) not in {
        plain(default) for default in defaults.values()
    }:
        return names
    if language is not None:
        base = language.split("-")[0].lower()
        extra = [defaults[base]] if base in defaults else []
    else:
        extra = list(defaults.values())
    return names + [n for n in extra if plain(n) != plain(color[COLOR_NAME])]


def active_for(baby_id: str) -> list[dict[str, Any]]:
    """Return a loaded baby's active colours."""
    return [c for c in _BY_BABY.get(baby_id, ()) if c.get(COLOR_ACTIVE, True)]


def plain(value: str) -> str:
    """Return a name without case or accents, for comparing."""
    decomposed = unicodedata.normalize("NFKD", value.strip().casefold())
    return "".join(char for char in decomposed if not unicodedata.combining(char))
