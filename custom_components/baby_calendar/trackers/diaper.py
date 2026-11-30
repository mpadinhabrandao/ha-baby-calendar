"""Diaper tracker: wet, dirty or both, with an optional stool type and colour."""

from typing import Any, Final

import probatio
from homeassistant.exceptions import ServiceValidationError

from ..calendar_strings import words
from ..const import DOMAIN, TRACKER_DIAPER
from ..stool_colors import (
    COLOR_ID,
    COLOR_NAME,
    active_for,
    color_name,
    find_by_name,
    is_active,
)
from ..store import Event, EventStore
from .base import Columns, Day, Tracker, TrackerState

CONTENT: Final = "content"
STOOL: Final = "stool"
COLOR: Final = "color"

WET: Final = "wet"
DIRTY: Final = "dirty"
BOTH: Final = "both"
CONTENTS: Final = (WET, DIRTY, BOTH)
WET_KINDS: Final = (WET, BOTH)
DIRTY_KINDS: Final = (DIRTY, BOTH)

STOOLS: Final = ("normal", "soft", "hard", "diarrhea")

EMOJI: Final = {WET: "💧", DIRTY: "💩", BOTH: "💧💩"}

# How long after a dirty diaper the stool type can still be added by button,
# and how long the stool prompt stays on.
STOOL_WINDOW: Final = 600


class DiaperTracker(Tracker):
    """Diaper changes."""

    key = TRACKER_DIAPER
    log_service = "log_diaper"
    log_fields = {
        probatio.Required(CONTENT): probatio.In(CONTENTS),
        probatio.Optional(STOOL): probatio.In(STOOLS),
        probatio.Optional(COLOR): str,
    }
    update_fields = {
        probatio.Optional(CONTENT): probatio.In(CONTENTS),
        probatio.Optional(STOOL): probatio.Maybe(probatio.In(STOOLS)),
        probatio.Optional(COLOR): probatio.Maybe(str),
    }

    def to_columns(self, fields: dict[str, Any]) -> Columns:
        """Store the content as the kind, the stool type and colour in the data."""
        data = {key: fields[key] for key in (STOOL, COLOR) if fields.get(key)}
        return Columns(kind=fields[CONTENT], data=data)

    def to_fields(self, event: Event) -> dict[str, Any]:
        """Return the content, the stool type and the colour."""
        return {
            CONTENT: event.kind,
            STOOL: event.data.get(STOOL),
            COLOR: event.data.get(COLOR),
        }

    def resolve(self, fields: dict[str, Any], baby_id: str) -> dict[str, Any]:
        """Accept a colour by its name as well as by its id."""
        color = fields.get(COLOR)
        if (
            color
            and not is_active(baby_id, color)
            and (found := find_by_name(baby_id, color)) is not None
        ):
            return {**fields, COLOR: found[COLOR_ID]}
        return fields

    def check(self, fields: dict[str, Any], baby_id: str | None = None) -> None:
        """Refuse a stool type or colour on a wet diaper, and unknown colours."""
        if fields.get(CONTENT) == WET and fields.get(STOOL):
            raise ServiceValidationError(
                translation_domain=DOMAIN, translation_key="stool_on_wet"
            )
        if (color := fields.get(COLOR)) is None:
            return
        if fields.get(CONTENT) == WET:
            raise ServiceValidationError(
                translation_domain=DOMAIN, translation_key="color_on_wet"
            )
        if baby_id is not None and not is_active(baby_id, color):
            raise _unknown_color(baby_id, color)

    def spoken_color(self, fields: dict[str, Any], baby_id: str) -> dict[str, Any]:
        """Turn a colour said by voice or an LLM into its id, by name only.

        Ids stay for services and buttons: by voice "yellow" must not reach a
        default colour the family renamed.
        """
        if not (color := fields.get(COLOR)):
            return fields
        if (found := find_by_name(baby_id, color)) is None:
            raise _unknown_color(baby_id, color)
        return {**fields, COLOR: found[COLOR_ID]}

    def normalise(self, fields: dict[str, Any], supplied: set[str]) -> dict[str, Any]:
        """Correcting the content to wet drops the stool type and colour."""
        if CONTENT in supplied and fields[CONTENT] == WET:
            return {
                **fields,
                **{key: None for key in (STOOL, COLOR) if key not in supplied},
            }
        return fields

    def summary(self, event: Event, language: str, now: int) -> str:
        """Return "💩 Dirty diaper (soft, yellow)" and the like."""
        text = words(language)
        title = f"{EMOJI[event.kind]} {text[f'diaper_{event.kind}']}"
        details = []
        if stool := event.data.get(STOOL):
            details.append(text[f"stool_{stool}"])
        if color := event.data.get(COLOR):
            details.append(color_name(event.baby_id, color))
        if details:
            title += f" ({', '.join(details)})"
        return title

    def compute(
        self, store: EventStore, baby_id: str, day: Day, now: int
    ) -> TrackerState:
        """Last changes, today's counts and the stool prompt."""
        last = store.last_event(baby_id, self.key)
        last_wet = store.last_event(baby_id, self.key, WET_KINDS)
        last_dirty = store.last_event(baby_id, self.key, DIRTY_KINDS)
        recorded = store.latest_recorded(baby_id, self.key)

        prompt_until = None
        needs_type = needs_color = False
        if (
            recorded is not None
            and recorded.kind in DIRTY_KINDS
            and recorded.created_ts + STOOL_WINDOW > now
        ):
            needs_type = not recorded.data.get(STOOL)
            needs_color = not recorded.data.get(COLOR)
            if needs_type or needs_color:
                prompt_until = recorded.created_ts + STOOL_WINDOW

        def count(kinds: tuple[str, ...] | None) -> int:
            return store.count_events(baby_id, self.key, day.start, day.end, kinds)

        return TrackerState(
            values={
                "diaper_last": last,
                "diaper_last_wet": last_wet,
                "diaper_last_dirty": last_dirty,
                "diaper_changes_today": count(None),
                "diaper_wet_today": count(WET_KINDS),
                "diaper_dirty_today": count(DIRTY_KINDS),
                "stool_prompt": prompt_until is not None,
                "stool_needs_type": needs_type,
                "stool_needs_color": needs_color,
                "latest_recorded": recorded,
            },
            refresh_at=prompt_until,
        )


DIAPER = DiaperTracker()


def _unknown_color(baby_id: str, color: str) -> ServiceValidationError:
    return ServiceValidationError(
        translation_domain=DOMAIN,
        translation_key="unknown_stool_color",
        translation_placeholders={
            "color": color,
            "colors": ", ".join(c[COLOR_NAME] for c in active_for(baby_id)),
        },
    )
