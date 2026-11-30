"""Answers to questions about a baby, for the LLM tools and the intents.

The status comes from what the coordinator already holds for the dashboard,
so it costs no database access and matches the sensors.
"""

from datetime import datetime
from typing import Any, Final

from homeassistant.core import HomeAssistant
from homeassistant.util import dt as dt_util

from .const import MED_DOSE, MED_ID, MED_NAME, TRACKER_MEDICATION
from .models import BabyConfigEntry
from .services import now_ts
from .store import Event
from .trackers import TRACKERS
from .trackers.medication import medications
from .voice import TRACKER_NAMES, clock, spoken

# Today's figures of each tracker: the count, and a total with its unit.
TODAY: Final[dict[str, tuple[str, str | None, str | None]]] = {
    "diaper": ("diaper_changes_today", None, None),
    "bottle": ("bottle_count_today", "bottle_ml_today", "ml"),
    "breastfeeding": (
        "breastfeeding_feeds_today",
        "breastfeeding_duration_today",
        "min",
    ),
    "sleep": ("sleep_count_today", "sleep_duration_today", "min"),
    "solids": ("solids_count_today", None, None),
    "pumping": ("pumping_count_today", "pumping_ml_today", "ml"),
}
MEASUREMENTS: Final = ("weight", "length", "temperature")

WORDS: Final[dict[str, dict[str, str]]] = {
    "en": {
        "hour": "hour",
        "hours": "hours",
        "minute": "minute",
        "minutes": "minutes",
        "day": "day",
        "days": "days",
        "and": "and",
        "under_a_minute": "less than a minute",
        "at": "at {time}",
        "yesterday": "yesterday at {time}",
        "tomorrow": "tomorrow at {time}",
        "on_day": "on {day} at {time}",
        "left": "left",
        "right": "right",
        "both": "both sides",
    },
    "pt": {
        "hour": "hora",
        "hours": "horas",
        "minute": "minuto",
        "minutes": "minutos",
        "day": "dia",
        "days": "dias",
        "and": "e",
        "under_a_minute": "menos de um minuto",
        "at": "às {time}",
        "yesterday": "ontem às {time}",
        "tomorrow": "amanhã às {time}",
        "on_day": "a {day} às {time}",
        "left": "esquerda",
        "right": "direita",
        "both": "os dois lados",
    },
}

ANSWERS: Final[dict[str, dict[str, str]]] = {
    "en": {
        "last": "{what}, {when}, {ago} ago.",
        "last_side": "The last breastfeed was on the {side}, {when}, {ago} ago.",
        "ago": "{ago} ago, {when}.",
        "woke": "Awake for {ago}, since {when}.",
        "running": "{activity} for {ago}, since {when}.",
        "not_running": "There is no {name} running.",
        "none": "There are no {name} entries yet.",
        "today_count": "{count} {noun} today.",
        "today_total": "{total} today, in {count} {noun}.",
        "measurement": "{name}: {value}, {when}.",
        "given": "Yes, {medication} was given {when}.",
        "not_given": "Not yet today.",
        "due_since": "{medication} is due since {time}.",
        "next": "The next one is {when}.",
        "sleeping": "Sleeping",
        "feeding": "Feeding",
    },
    "pt": {
        "last": "{what}, {when}, há {ago}.",
        "last_side": "A última mamada foi à {side}, {when}, há {ago}.",
        "ago": "Há {ago}, {when}.",
        "woke": "Acordado há {ago}, desde as {time}.",
        "running": "{activity} há {ago}, desde as {time}.",
        "not_running": "Não há {name} a decorrer.",
        "none": "Ainda não há registos de {name}.",
        "today_count": "{count} {noun} hoje.",
        "today_total": "{total} hoje, em {count} {noun}.",
        "measurement": "{name}: {value}, {when}.",
        "given": "Sim, {medication} foi dado {when}.",
        "not_given": "Ainda não foi dado hoje.",
        "due_since": "{medication} está por dar desde as {time}.",
        "next": "A próxima é {when}.",
        "sleeping": "A dormir",
        "feeding": "A mamar",
    },
}

# Singular and plural nouns for today's counts.
NOUNS: Final[dict[str, dict[str, tuple[str, str]]]] = {
    "en": {
        "diaper": ("diaper", "diapers"),
        "bottle": ("bottle", "bottles"),
        "breastfeeding": ("feed", "feeds"),
        "sleep": ("sleep", "sleeps"),
        "solids": ("meal", "meals"),
        "pumping": ("pumping", "pumpings"),
    },
    "pt": {
        "diaper": ("fralda", "fraldas"),
        "bottle": ("biberão", "biberões"),
        "breastfeeding": ("mamada", "mamadas"),
        "sleep": ("sono", "sonos"),
        "solids": ("refeição", "refeições"),
        "pumping": ("extração", "extrações"),
    },
}

MEASUREMENT_NAMES: Final[dict[str, dict[str, str]]] = {
    "en": {"weight": "Weight", "length": "Length", "temperature": "Temperature"},
    "pt": {"weight": "Peso", "length": "Comprimento", "temperature": "Temperatura"},
}


def base(language: str | None) -> str:
    """Return "pt" or "en" for a language such as "pt-PT"."""
    value = (language or "en").split("-")[0].lower()
    return value if value in WORDS else "en"


def _local(timestamp: int) -> datetime:
    return dt_util.as_local(dt_util.utc_from_timestamp(timestamp))


def when(timestamp: int, now: int | None = None) -> str:
    """Return a time as "HH:MM" today, else "YYYY-MM-DD HH:MM", for tools."""
    moment, today = _local(timestamp), _local(now if now is not None else now_ts())
    if moment.date() == today.date():
        return moment.strftime("%H:%M")
    return moment.strftime("%Y-%m-%d %H:%M")


def spoken_when(timestamp: int, language: str | None, now: int | None = None) -> str:
    """Return "às 21:30", "ontem às 21:30", "amanhã às 09:30" or a date."""
    words = WORDS[base(language)]
    moment, today = _local(timestamp), _local(now if now is not None else now_ts())
    time = moment.strftime("%H:%M")
    days = (moment.date() - today.date()).days
    if days == 0:
        return words["at"].format(time=time)
    if days == -1:
        return words["yesterday"].format(time=time)
    if days == 1:
        return words["tomorrow"].format(time=time)
    return words["on_day"].format(day=moment.strftime("%d/%m"), time=time)


def spoken_duration(seconds: float, language: str | None) -> str:
    """Return "2 horas e 10 minutos" and the like."""
    words = WORDS[base(language)]
    minutes = int(seconds // 60)
    if minutes < 1:
        return words["under_a_minute"]
    days, rest = divmod(minutes, 24 * 60)
    hours, minutes = divmod(rest, 60)
    parts = []
    for amount, one, many in (
        (days, "day", "days"),
        (hours, "hour", "hours"),
        (minutes, "minute", "minutes"),
    ):
        if amount:
            parts.append(f"{amount} {words[one] if amount == 1 else words[many]}")
    if days:
        parts = parts[:2]
    if len(parts) == 1:
        return parts[0]
    return f"{', '.join(parts[:-1])} {words['and']} {parts[-1]}"


def entry_info(hass: HomeAssistant, event: Event, now: int) -> dict[str, Any]:
    """Return an entry's title, times and fields, for the tools."""
    tracker = TRACKERS[event.tracker]
    entry: dict[str, Any] = {
        "title": tracker.summary(event, hass.config.language, now),
        "time": when(event.start_ts, now),
        "minutes_ago": max(0, round((now - event.start_ts) / 60)),
        "entry_id": event.id,
    }
    if event.kind:
        entry["kind"] = event.kind
    if event.amount is not None:
        entry["amount"] = event.amount
    if event.end_ts is not None:
        entry["ended"] = when(event.end_ts, now)
        entry["duration_minutes"] = round((event.end_ts - event.start_ts) / 60)
    if event.notes:
        entry["notes"] = event.notes
    return entry


def status(hass: HomeAssistant, entry: BabyConfigEntry) -> dict[str, Any]:
    """Return a baby's current status, from the dashboard's own figures."""
    data = entry.runtime_data
    state = data.coordinator.data or {}
    now = now_ts()
    trackers: dict[str, Any] = {}
    for key in TRACKERS:
        if key == TRACKER_MEDICATION or key not in data.trackers or key not in state:
            continue
        values = state[key]
        item: dict[str, Any] = {}
        if (last := values.get(f"{key}_last")) is not None:
            item["last"] = entry_info(hass, last, now)
        if (running := values.get(f"{key}_running")) is not None:
            item["running_since"] = when(running.start_ts, now)
            item["running_minutes"] = max(0, round((now - running.start_ts) / 60))
        if key in TODAY:
            count_key, total_key, unit = TODAY[key]
            item["today_count"] = values.get(count_key)
            if total_key:
                item[f"today_{unit}"] = values.get(total_key)
        if key in MEASUREMENTS:
            item["value"] = values.get(key)
        trackers[key] = item
    meds: list[dict[str, Any]] = []
    med_state = state.get(TRACKER_MEDICATION, {})
    for med in medications(entry.options, active=True):
        values = med_state.get(med[MED_ID], {})
        item = {"name": med[MED_NAME], "dose": med.get(MED_DOSE)}
        if (last := values.get("last_dose")) is not None:
            item["last_dose"] = when(last.start_ts, now)
        item["doses_today"] = values.get("doses_today", 0)
        item["due"] = bool(values.get("due"))
        if (next_dose := values.get("next_dose")) is not None:
            item["next_dose"] = when(int(next_dose.timestamp()), now)
        meds.append(item)
    return {
        "baby": data.name,
        "now": when(now, now),
        "trackers": trackers,
        "medications": meds,
    }


# --------------------------------------------------------------- spoken


def _values(entry: BabyConfigEntry, key: str) -> dict[str, Any]:
    return (entry.runtime_data.coordinator.data or {}).get(key, {})


def answer_last(
    hass: HomeAssistant, entry: BabyConfigEntry, key: str, language: str | None
) -> str:
    """Answer "when was the last ...?"."""
    lang = base(language)
    last = _values(entry, key).get(f"{key}_last")
    if last is None:
        return ANSWERS[lang]["none"].format(name=TRACKER_NAMES[lang][key])
    now = now_ts()
    title = spoken(TRACKERS[key].summary(last, hass.config.language, now))
    return ANSWERS[lang]["last"].format(
        what=title[:1].upper() + title[1:],
        when=spoken_when(last.start_ts, lang, now),
        ago=spoken_duration(now - last.start_ts, lang),
    )


def answer_last_side(entry: BabyConfigEntry, language: str | None) -> str:
    """Answer "which side was last?"."""
    lang = base(language)
    values = _values(entry, "breastfeeding")
    last = values.get("breastfeeding_running") or values.get("breastfeeding_last")
    if last is None or not last.kind:
        return ANSWERS[lang]["none"].format(name=TRACKER_NAMES[lang]["breastfeeding"])
    now = now_ts()
    return ANSWERS[lang]["last_side"].format(
        side=WORDS[lang].get(last.kind, last.kind),
        when=spoken_when(last.start_ts, lang, now),
        ago=spoken_duration(now - last.start_ts, lang),
    )


def answer_how_long_ago(entry: BabyConfigEntry, key: str, language: str | None) -> str:
    """Answer "how long ago did ...?"; for sleep, since waking up."""
    lang = base(language)
    values = _values(entry, key)
    last = values.get(f"{key}_last")
    if last is None:
        return ANSWERS[lang]["none"].format(name=TRACKER_NAMES[lang][key])
    now = now_ts()
    if key == "sleep":
        if values.get("sleep_running") is not None:
            return answer_running(entry, key, lang)
        end = last.end_ts or last.start_ts
        return ANSWERS[lang]["woke"].format(
            ago=spoken_duration(now - end, lang), when=clock(end), time=clock(end)
        )
    return ANSWERS[lang]["ago"].format(
        ago=spoken_duration(now - last.start_ts, lang),
        when=spoken_when(last.start_ts, lang, now),
    )


def answer_running(entry: BabyConfigEntry, key: str, language: str | None) -> str:
    """Answer "for how long has ... been running?"."""
    lang = base(language)
    running = _values(entry, key).get(f"{key}_running")
    if running is None:
        return ANSWERS[lang]["not_running"].format(name=TRACKER_NAMES[lang][key])
    now = now_ts()
    activity = ANSWERS[lang]["sleeping" if key == "sleep" else "feeding"]
    return ANSWERS[lang]["running"].format(
        activity=activity,
        ago=spoken_duration(now - running.start_ts, lang),
        when=clock(running.start_ts),
        time=clock(running.start_ts),
    )


def answer_today(
    entry: BabyConfigEntry, key: str, measure: str, language: str | None
) -> str:
    """Answer "how many / how much ... today?"."""
    lang = base(language)
    values = _values(entry, key)
    count_key, total_key, unit = TODAY[key]
    count = values.get(count_key) or 0
    one, many = NOUNS[lang][key]
    noun = one if count == 1 else many
    if measure == "count" or total_key is None:
        return ANSWERS[lang]["today_count"].format(count=count, noun=noun)
    total = values.get(total_key) or 0
    text = (
        spoken_duration(total * 60, lang) if unit == "min" else f"{round(total):g} ml"
    )
    return ANSWERS[lang]["today_total"].format(total=text, count=count, noun=noun)


def answer_measurement(
    hass: HomeAssistant, entry: BabyConfigEntry, key: str, language: str | None
) -> str:
    """Answer "what was the latest weight / length / temperature?"."""
    lang = base(language)
    last = _values(entry, key).get(f"{key}_last")
    if last is None:
        return ANSWERS[lang]["none"].format(name=TRACKER_NAMES[lang][key])
    now = now_ts()
    return ANSWERS[lang]["measurement"].format(
        name=MEASUREMENT_NAMES[lang][key],
        value=spoken(TRACKERS[key].summary(last, hass.config.language, now)),
        when=spoken_when(last.start_ts, lang, now),
    )


def answer_medication(
    entry: BabyConfigEntry, med_id: str, name: str, language: str | None
) -> str:
    """Answer "was ... given today?" with the next dose."""
    lang = base(language)
    values = _values(entry, TRACKER_MEDICATION).get(med_id, {})
    now = now_ts()
    texts = ANSWERS[lang]
    last, next_dose = values.get("last_dose"), values.get("next_dose")
    parts = []
    today = _local(now).date()
    if last is not None and _local(last.start_ts).date() == today:
        parts.append(
            texts["given"].format(
                medication=name, when=spoken_when(last.start_ts, lang, now)
            )
        )
    elif values.get("due") and next_dose is not None:
        parts.append(
            texts["due_since"].format(
                medication=name, time=clock(int(next_dose.timestamp()))
            )
        )
        next_dose = None
    else:
        parts.append(texts["not_given"])
    if next_dose is not None:
        parts.append(
            texts["next"].format(
                when=spoken_when(int(next_dose.timestamp()), lang, now)
            )
        )
    return " ".join(parts)
