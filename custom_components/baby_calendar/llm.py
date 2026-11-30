"""Tools for LLM conversation agents that use the Assist API.

An agent such as OpenAI or Anthropic calls these to record entries, start
and stop timers, record doses and undo, through the same code as the actions.
"""

from collections.abc import Awaitable, Callable
from datetime import datetime, timedelta
from typing import Any, Final, override

import probatio
from homeassistant.components.llm import LLMTools
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.llm import (
    LLM_API_ASSIST,
    LLMContext,
    Tool,
    ToolAnnotations,
    ToolInput,
    ToolResult,
)
from homeassistant.util import dt as dt_util

from . import stool_colors
from .const import DOMAIN, MED_DOSE, MED_NAME
from .data import async_get_store, async_run
from .models import BabyConfigEntry
from .queries import entry_info, status
from .services import (
    async_delete,
    async_log,
    async_log_dose,
    async_log_duration,
    async_set_stool_details,
    async_start_timer,
    async_stop_timer,
    event_and_entry,
    find_medication,
    now_ts,
)
from .store import Event
from .trackers import TIMED_TRACKERS, TRACKERS
from .trackers.base import Tracker
from .trackers.bottle import CONTENTS as BOTTLE_CONTENTS
from .trackers.breastfeeding import SIDES as BREAST_SIDES
from .trackers.diaper import CONTENTS as DIAPER_CONTENTS
from .trackers.diaper import DIAPER, STOOLS
from .trackers.medication import medications
from .trackers.pumping import SIDES as PUMPING_SIDES
from .trackers.timed import TimedTracker
from .voice import (
    VoiceError,
    clock,
    describe,
    error_message,
    loaded_babies,
    needs_stool,
    resolve_baby,
    resolve_time,
)

PREFIX: Final = f"{DOMAIN}__"
MAX_MINUTES_AGO: Final = 7 * 24 * 60

_RECORDS = ToolAnnotations(
    read_only=False, destructive=False, idempotent=False, open_world=False
)
_DELETES = ToolAnnotations(
    read_only=False, destructive=True, idempotent=False, open_world=False
)

# What each tracker's tools take, besides the baby, the time and the notes.
# The keys match the trackers' own fields, which they validate again.
_FIELDS: Final[dict[str, dict[Any, Any]]] = {
    "diaper": {
        probatio.Required(
            "content",
            description="wet = pee only, dirty = poop only, both = pee and poop",
        ): probatio.In(DIAPER_CONTENTS),
        probatio.Optional(
            "stool", description="Consistency of the poop, only for a dirty diaper"
        ): probatio.In(STOOLS),
        probatio.Optional(
            "color",
            description="Colour of the poop, one of the baby's stool colours by "
            "name, only for a dirty diaper",
        ): str,
    },
    "bottle": {
        probatio.Required("amount", description="Amount drunk, in ml"): probatio.Coerce(
            float
        ),
        probatio.Optional("content", description="What the bottle held"): probatio.In(
            BOTTLE_CONTENTS
        ),
    },
    "breastfeeding": {
        probatio.Optional("side", description="Breast fed from"): probatio.In(
            BREAST_SIDES
        ),
    },
    "sleep": {},
    "solids": {},
    "pumping": {
        probatio.Required(
            "amount", description="Amount pumped, in ml"
        ): probatio.Coerce(float),
        probatio.Optional("side", description="Breast pumped"): probatio.In(
            PUMPING_SIDES
        ),
    },
    "weight": {
        probatio.Required("value", description="Weight in grams"): probatio.Coerce(
            float
        ),
    },
    "length": {
        probatio.Required(
            "value", description="Length in centimetres"
        ): probatio.Coerce(float),
    },
    "temperature": {
        probatio.Required(
            "value", description="Body temperature in degrees Celsius"
        ): probatio.Coerce(float),
    },
}

_WHAT: Final = {
    "diaper": "a diaper change",
    "bottle": "a bottle feed",
    "breastfeeding": "a finished breastfeed of a known duration",
    "sleep": "a finished sleep of a known duration",
    "solids": "a meal of solid food; put what was eaten in the notes",
    "pumping": "breast milk pumped",
    "weight": "the baby's weight",
    "length": "the baby's length",
    "temperature": "the baby's body temperature",
}

_BABY = probatio.Optional(
    "baby", description="The baby's name; may be left out when there is only one baby"
)
_TIME = probatio.Optional(
    "time",
    description="Local date and time it happened, 'YYYY-MM-DD HH:MM'; leave out for now",
)
_MINUTES_AGO = probatio.Optional(
    "minutes_ago", description="How many minutes ago it happened; leave out for now"
)
_NOTES = probatio.Optional("notes", description="Free text to keep with the entry")


class BabyTool(Tool):
    """A Baby Calendar tool: resolves the baby and reports errors as data."""

    integration = DOMAIN
    annotations = _RECORDS

    def __init__(
        self,
        name: str,
        description: str,
        fields: dict[Any, Any],
        run: Callable[[HomeAssistant, BabyConfigEntry, dict], Awaitable[Event]] | None,
        *,
        with_baby: bool = True,
        with_time: bool = True,
    ) -> None:
        """Create a tool that runs ``run`` for the resolved baby."""
        self.name = f"{PREFIX}{name}"
        self.description = description
        schema: dict[Any, Any] = {}
        if with_baby:
            schema[_BABY] = str
        schema |= fields
        if with_time:
            schema[_TIME] = str
            schema[_MINUTES_AGO] = probatio.All(
                probatio.Coerce(int), probatio.Range(min=0, max=MAX_MINUTES_AGO)
            )
            schema[_NOTES] = str
        self.parameters = probatio.Schema(schema)
        self._run = run
        self._with_baby = with_baby

    @override
    async def async_call(
        self, hass: HomeAssistant, tool_input: ToolInput, llm_context: LLMContext
    ) -> ToolResult:
        """Validate the arguments, record and describe the entry."""
        try:
            args = self.parameters(tool_input.tool_args)
            entry = resolve_baby(hass, args.get("baby")) if self._with_baby else None
            event, entry = await self._call(hass, entry, args)
        except (VoiceError, probatio.Invalid) as err:
            return ToolResult(data={"error": str(err)}, error=True)
        except HomeAssistantError as err:
            return ToolResult(data={"error": error_message(err)}, error=True)
        data = describe(hass, entry, event)
        if needs_stool(event):
            data["ask"] = "stool"
        return ToolResult(data=data)

    async def _call(
        self, hass: HomeAssistant, entry: BabyConfigEntry | None, args: dict
    ) -> tuple[Event, BabyConfigEntry]:
        assert entry is not None
        assert self._run is not None
        return await self._run(hass, entry, args), entry


def _tracker_fields(tracker: Tracker, args: dict) -> dict[str, Any]:
    fields = {
        str(key): args[str(key)] for key in _FIELDS[tracker.key] if str(key) in args
    }
    try:
        return probatio.Schema(tracker.log_fields)(fields)
    except probatio.Invalid as err:
        raise VoiceError(f"Invalid {tracker.key}: {err}") from err


def _log_tool(tracker: Tracker) -> Tool:
    async def run(hass: HomeAssistant, entry: BabyConfigEntry, args: dict) -> Event:
        fields = _tracker_fields(tracker, args)
        if tracker is DIAPER:
            fields = DIAPER.spoken_color(fields, entry.runtime_data.baby_id)
        return await async_log(
            hass,
            entry,
            tracker,
            fields,
            when=resolve_time(args),
            notes=args.get("notes"),
        )

    return BabyTool(
        f"log_{tracker.key}", f"Record {_WHAT[tracker.key]}.", _FIELDS[tracker.key], run
    )


def _timed_tools(tracker: TimedTracker) -> list[Tool]:
    duration = probatio.Required(
        "duration_minutes", description="How long it lasted, in minutes"
    )

    async def log(hass: HomeAssistant, entry: BabyConfigEntry, args: dict) -> Event:
        return await async_log_duration(
            hass,
            entry,
            tracker,
            _tracker_fields(tracker, args),
            timedelta(minutes=args["duration_minutes"]),
            end=resolve_time(args),
            notes=args.get("notes"),
        )

    async def start(hass: HomeAssistant, entry: BabyConfigEntry, args: dict) -> Event:
        return await async_start_timer(
            hass,
            entry,
            tracker,
            _tracker_fields(tracker, args),
            when=resolve_time(args),
            notes=args.get("notes"),
        )

    async def stop(hass: HomeAssistant, entry: BabyConfigEntry, args: dict) -> Event:
        return await async_stop_timer(hass, entry, tracker, when=resolve_time(args))

    what = "breastfeed" if tracker.key == "breastfeeding" else "sleep"
    return [
        BabyTool(
            f"log_{tracker.key}",
            f"Record {_WHAT[tracker.key]}. The time is when it ended.",
            {
                duration: probatio.All(probatio.Coerce(float), probatio.Range(min=1)),
                **_FIELDS[tracker.key],
            },
            log,
        ),
        BabyTool(
            f"start_{tracker.key}",
            f"Start the {what} timer, when the baby starts to {what}.",
            _FIELDS[tracker.key],
            start,
        ),
        BabyTool(
            f"stop_{tracker.key}",
            f"Stop the running {what} timer and record the {what}.",
            {},
            stop,
        ),
    ]


def _stool_tool() -> Tool:
    async def run(hass: HomeAssistant, entry: BabyConfigEntry, args: dict) -> Event:
        if not args.get("stool") and not args.get("color"):
            raise VoiceError("Give the stool type, the colour or both.")
        color = args.get("color")
        if color:
            color = DIAPER.spoken_color({"color": color}, entry.runtime_data.baby_id)[
                "color"
            ]
        return await async_set_stool_details(
            hass, entry, stool=args.get("stool"), color=color
        )

    return BabyTool(
        "set_stool",
        "Set the stool type, the colour or both on the baby's latest dirty "
        "diaper of the last 10 minutes, after asking how the poop was.",
        {
            probatio.Optional(
                "stool", description="Consistency of the poop"
            ): probatio.In(STOOLS),
            probatio.Optional("color", description="Colour of the poop, by name"): str,
        },
        run,
        with_time=False,
    )


def _medication_tool() -> Tool:
    async def run(hass: HomeAssistant, entry: BabyConfigEntry, args: dict) -> Event:
        try:
            medication = find_medication(entry, args["medication"])
        except HomeAssistantError as err:
            names = [med[MED_NAME] for med in medications(entry.options, active=True)]
            raise VoiceError(
                f"{entry.runtime_data.name} has no active medication "
                f"{args['medication']!r}. Active: {', '.join(names) or 'none'}."
            ) from err
        return await async_log_dose(
            hass, entry, medication, when=resolve_time(args), notes=args.get("notes")
        )

    return BabyTool(
        "log_medication",
        "Record a dose of one of the baby's medications, given by its name.",
        {probatio.Required("medication", description="The medication's name"): str},
        run,
    )


_READS = ToolAnnotations(
    read_only=True, destructive=False, idempotent=True, open_world=False
)
MAX_PERIOD_DAYS: Final = 31
MAX_ENTRIES: Final = 200


class StatusTool(Tool):
    """A baby's current status: last entries, today, timers, medications."""

    name = f"{PREFIX}get_status"
    description = (
        "Get a baby's current status: for each tracker the last entry (time, "
        "minutes ago, side or amount, duration), today's count and totals, "
        "running timers, latest measurements, and each medication's last and "
        "next dose and whether a dose is due. Use it to answer questions about "
        "the baby."
    )
    parameters = probatio.Schema({_BABY: str})
    integration = DOMAIN
    annotations = _READS

    @override
    async def async_call(
        self, hass: HomeAssistant, tool_input: ToolInput, llm_context: LLMContext
    ) -> ToolResult:
        """Return the status of the named or only baby."""
        try:
            args = self.parameters(tool_input.tool_args)
            entry = resolve_baby(hass, args.get("baby"))
        except (VoiceError, probatio.Invalid) as err:
            return ToolResult(data={"error": str(err)}, error=True)
        return ToolResult(data=status(hass, entry))


def _local_time(value: str, name: str) -> datetime:
    moment = dt_util.parse_datetime(value)
    if moment is None:
        raise VoiceError(f"Cannot read {name} {value!r}; use 'YYYY-MM-DD HH:MM'.")
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=dt_util.get_default_time_zone())
    return moment


class ListEntriesTool(Tool):
    """A baby's entries of a period, optionally of one tracker."""

    name = f"{PREFIX}list_entries"
    description = (
        "List a baby's entries between two local times, oldest first, "
        "optionally of one tracker. Use it for questions about a period, such "
        f"as yesterday or the last hours. At most {MAX_PERIOD_DAYS} days."
    )
    parameters = probatio.Schema(
        {
            _BABY: str,
            probatio.Required(
                "start", description="Local start, 'YYYY-MM-DD HH:MM'"
            ): str,
            probatio.Required("end", description="Local end, 'YYYY-MM-DD HH:MM'"): str,
            probatio.Optional("tracker", description="Only this tracker"): probatio.In(
                list(TRACKERS)
            ),
        }
    )
    integration = DOMAIN
    annotations = _READS

    @override
    async def async_call(
        self, hass: HomeAssistant, tool_input: ToolInput, llm_context: LLMContext
    ) -> ToolResult:
        """List the entries of the period."""
        try:
            args = self.parameters(tool_input.tool_args)
            entry = resolve_baby(hass, args.get("baby"))
            start = _local_time(args["start"], "start")
            end = _local_time(args["end"], "end")
            if end <= start:
                raise VoiceError("The end must be after the start.")
            if end - start > timedelta(days=MAX_PERIOD_DAYS):
                raise VoiceError(f"The period can be at most {MAX_PERIOD_DAYS} days.")
        except (VoiceError, probatio.Invalid) as err:
            return ToolResult(data={"error": str(err)}, error=True)
        store = await async_get_store(hass)
        events = await async_run(
            hass,
            store.list_events,
            entry.runtime_data.baby_id,
            int(start.timestamp()),
            int(end.timestamp()),
            args.get("tracker"),
            tuple(TIMED_TRACKERS),
        )
        now = now_ts()
        data: dict[str, Any] = {
            "baby": entry.runtime_data.name,
            "entries": [
                {"tracker": event.tracker, **entry_info(hass, event, now)}
                for event in events[:MAX_ENTRIES]
            ],
        }
        if len(events) > MAX_ENTRIES:
            data["truncated"] = True
        return ToolResult(data=data)


class DeleteEntryTool(BabyTool):
    """Undo an entry another tool recorded."""

    annotations = _DELETES

    def __init__(self) -> None:
        """Create the undo tool."""
        super().__init__(
            "delete_entry",
            "Delete an entry recorded by mistake, by the entry_id a tool returned.",
            {probatio.Required("entry_id"): str},
            None,
            with_baby=False,
            with_time=False,
        )

    @override
    async def _call(
        self, hass: HomeAssistant, entry: BabyConfigEntry | None, args: dict
    ) -> tuple[Event, BabyConfigEntry]:
        event, entry = await event_and_entry(hass, args["entry_id"])
        await async_delete(hass, entry, event)
        return event, entry

    @override
    async def async_call(
        self, hass: HomeAssistant, tool_input: ToolInput, llm_context: LLMContext
    ) -> ToolResult:
        """Delete the entry and say what was deleted."""
        result = await super().async_call(hass, tool_input, llm_context)
        if result.error:
            return result
        data = dict(result.data)
        data["deleted"] = data.pop("recorded")
        return ToolResult(data=data)


def _prompt(babies: list[BabyConfigEntry]) -> str:
    lines = [
        "Baby Calendar records baby care entries with the baby_calendar__ tools.",
        "Babies:",
    ]
    for entry in babies:
        data = entry.runtime_data
        trackers = ", ".join(key for key in TRACKERS if key in data.trackers) or "none"
        meds = [
            f"{med[MED_NAME]} ({med[MED_DOSE]})" if med.get(MED_DOSE) else med[MED_NAME]
            for med in medications(entry.options, active=True)
        ]
        line = f"- {data.name}: trackers {trackers}"
        if meds:
            line += f"; medications {', '.join(meds)}"
        if "diaper" in data.trackers and (
            colors := stool_colors.active_for(data.baby_id)
        ):
            names = ", ".join(c[stool_colors.COLOR_NAME] for c in colors)
            line += f"; stool colours {names}"
        for key in TIMED_TRACKERS:
            values = data.coordinator.data.get(key) if data.coordinator.data else None
            if values and (running := values.get(f"{key}_running")):
                side = f" on the {running.kind} side" if running.kind else ""
                line += f"; {key} timer running{side} since {clock(running.start_ts)}"
        lines.append(line)
    now = dt_util.now().strftime("%Y-%m-%d %H:%M")
    lines += [
        f"Current local time: {now}.",
        "While a timer runs, a sentence saying the activity stopped or ended "
        "(for example 'parei de dar de mamar', 'acabou', 'terminei', 'acordou') "
        "means stopping that timer with its stop tool, not anything else.",
        "After recording, confirm in one short sentence what was recorded and when; "
        "for an entry with an end, say from when to when. "
        "To undo, delete the entry by the entry_id the tool returned.",
        "Fill only what the person said: never add a stool type, colour, "
        "amount, side, unit or notes they did not say, and never pick a default "
        "for them. Leave an optional field out instead.",
        "A sentence saying the baby pooped or peed is a new diaper: record it "
        "with baby_calendar__log_diaper, even if a diaper was recorded minutes "
        "ago.",
        "When a result has ask: stool, ask how the poop was (normal, soft, hard "
        "or diarrhea, and its colour when the baby has stool colours) and set "
        "what is answered with baby_calendar__set_stool. Use set_stool only for "
        "that answer.",
        "For questions about the babies (last feed, side, diapers today, sleep, "
        "medications), use baby_calendar__get_status, or "
        "baby_calendar__list_entries for a period; do not guess or read other "
        "entities. Answer in one or two short sentences.",
    ]
    return "\n".join(lines)


@callback
def async_get_tools(
    hass: HomeAssistant, llm_context: LLMContext, api_id: str
) -> LLMTools | None:
    """Return the tools of the trackers in use, with the babies as context."""
    if api_id != LLM_API_ASSIST:
        return None
    babies = loaded_babies(hass)
    if not babies:
        return None
    enabled = {key for entry in babies for key in entry.runtime_data.trackers}
    tools: list[Tool] = []
    for key, tracker in TRACKERS.items():
        if key not in enabled or key not in _FIELDS:
            continue
        if isinstance(tracker, TimedTracker):
            tools.extend(_timed_tools(tracker))
        else:
            tools.append(_log_tool(tracker))
    if any(medications(entry.options, active=True) for entry in babies):
        tools.append(_medication_tool())
    tools.append(DeleteEntryTool())
    if "diaper" in enabled:
        tools.append(_stool_tool())
    tools += [StatusTool(), ListEntriesTool()]
    return LLMTools(tools=tools, prompt=_prompt(babies))
