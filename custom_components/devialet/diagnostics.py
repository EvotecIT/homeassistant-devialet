"""Diagnostics support for Devialet."""

from __future__ import annotations

import platform
from dataclasses import asdict
from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.const import CONF_HOST, CONF_PORT
from homeassistant.const import __version__ as HA_VERSION
from homeassistant.core import HomeAssistant
from homeassistant.loader import async_get_integration

from .const import CONF_PATH
from .coordinator import DevialetConfigEntry

TO_REDACT = {
    CONF_HOST,
    CONF_PORT,
    CONF_PATH,
    "device_id",
    "group_id",
    "system_id",
    "installation_id",
    "serial",
    "source_id",
    "unique_id",
    "title",
    "device_name",
    "system_name",
    "peer_device_name",
    "artist",
    "album",
    "cover_art_url",
}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: DevialetConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    integration = await async_get_integration(hass, "devialet")
    report: dict[str, Any] = {
        "diagnostic_schema_version": 1,
        "environment": {
            "home_assistant_version": HA_VERSION,
            "integration_version": integration.version,
            "python_version": platform.python_version(),
        },
        "entry_state": entry.state.value,
    }
    if getattr(entry, "runtime_data", None) is None:
        return {
            **report,
            "health": {"has_snapshot": False, "last_update_success": None},
        }
    snapshot = (
        asdict(entry.runtime_data.data) if entry.runtime_data.data is not None else {}
    )
    # HA redaction traverses lists and dicts; dataclasses preserve source tuples.
    if snapshot:
        snapshot["sources"] = list(snapshot["sources"])
    coordinator = entry.runtime_data
    error = coordinator.last_exception
    interval = coordinator.update_interval
    return {
        **report,
        "health": {
            "has_snapshot": coordinator.data is not None,
            "last_update_success": coordinator.last_update_success,
            "last_error_type": type(error).__name__ if error is not None else None,
            "poll_interval_seconds": interval.total_seconds() if interval else None,
        },
        "entry": async_redact_data(entry.as_dict(), TO_REDACT),
        "snapshot": async_redact_data(snapshot, TO_REDACT),
    }
