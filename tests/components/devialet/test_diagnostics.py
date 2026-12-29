"""Privacy contracts for downloaded Devialet diagnostics."""

from dataclasses import asdict
from types import SimpleNamespace

import pytest
from homeassistant.components.diagnostics import REDACTED
from homeassistant.setup import async_setup_component

from custom_components.devialet.diagnostics import async_get_config_entry_diagnostics
from custom_components.devialet.models import (
    DevialetDeviceInfo,
    DevialetSnapshot,
    DevialetSource,
    DevialetSourceState,
    DevialetSystemInfo,
)
from tests.components.devialet.test_init import _mock_refresh_endpoints
from tests.conftest import DEVICE_PAYLOAD, SYSTEM_PAYLOAD, TEST_HOST, TEST_SERIAL


async def test_downloaded_diagnostics_are_serializable_and_redacted(
    hass, hass_client, mock_config_entry, aioclient_mock
):
    """Exercise HA's actual download endpoint, including JSON conversion."""
    mock_config_entry.add_to_hass(hass)
    _mock_refresh_endpoints(aioclient_mock)
    assert await hass.config_entries.async_setup(mock_config_entry.entry_id)
    await hass.async_block_till_done()
    assert await async_setup_component(hass, "diagnostics", {})
    client = await hass_client()
    response = await client.get(
        f"/api/diagnostics/config_entry/{mock_config_entry.entry_id}"
    )
    assert response.status == 200
    text = await response.text()
    assert TEST_HOST not in text and TEST_SERIAL not in text
    downloaded = await response.json()
    assert downloaded["data"]["health"]["last_update_success"] is True
    assert downloaded["data"]["environment"]["integration_version"]
    assert downloaded["data"]["snapshot"]["device"]["serial"] == REDACTED
    assert downloaded["data"]["snapshot"]["device"]["model"] == "Dione"
    assert mock_config_entry.runtime_data.data.device.serial == TEST_SERIAL
    assert await hass.config_entries.async_unload(mock_config_entry.entry_id)


@pytest.mark.parametrize("with_media", [False, True])
async def test_diagnostics_redact_private_data_without_mutating_state(
    hass, mock_config_entry, with_media
) -> None:
    """Retain useful technical data without names, IDs, or media URLs."""
    source = DevialetSource("private-source-id", "private-device-id", "bluetooth")
    source_state = (
        DevialetSourceState.from_dict(
            {
                "source": {
                    "sourceId": source.source_id,
                    "deviceId": source.device_id,
                    "type": source.type,
                },
                "peerDeviceName": "Personal phone",
                "playingState": "playing",
                "metadata": {
                    "artist": "Private artist",
                    "album": "Private album",
                    "title": "Private recording",
                    "coverArtUrl": "https://example.invalid/art?token=private",
                    "duration": 120,
                    "mediaType": "audio",
                },
                "streamInfo": {"codec": "pcm", "samplingRate": 48000},
            }
        )
        if with_media
        else None
    )
    snapshot = DevialetSnapshot(
        device=DevialetDeviceInfo.from_dict(
            {**DEVICE_PAYLOAD, "deviceName": "Private bedroom"}
        ),
        system=DevialetSystemInfo.from_dict(
            {**SYSTEM_PAYLOAD, "systemName": "Private household"}
        ),
        sources=(source,),
        source_state=source_state,
        volume=None,
        night_mode=None,
        rendering_mode=None,
        led_mode=None,
        power_management=None,
    )
    mock_config_entry.runtime_data = SimpleNamespace(
        data=snapshot,
        last_exception=TimeoutError("secret"),
        last_update_success=False,
        update_interval=None,
    )
    before_entry = mock_config_entry.as_dict()
    before_snapshot = asdict(snapshot)

    result = await async_get_config_entry_diagnostics(hass, mock_config_entry)

    assert result["health"]["has_snapshot"]
    assert result["health"]["last_error_type"] == "TimeoutError"
    assert "secret" not in str(result["health"])
    assert result["entry"]["unique_id"] == REDACTED
    assert result["entry"]["title"] == REDACTED
    assert result["entry"]["data"]["host"] == REDACTED
    data = result["snapshot"]
    for key in (
        "device_id",
        "device_name",
        "serial",
        "installation_id",
        "group_id",
        "system_id",
    ):
        assert data["device"][key] == REDACTED
    for key in ("system_id", "system_name", "group_id"):
        assert data["system"][key] == REDACTED
    assert data["device"]["model"] == "Dione"
    assert data["device"]["release"]["version"] == "2.18.6"
    assert data["sources"][0]["source_id"] == REDACTED
    assert data["sources"][0]["device_id"] == REDACTED
    assert data["sources"][0]["type"] == "bluetooth"
    if with_media:
        assert data["source_state"]["peer_device_name"] == REDACTED
        for key in ("artist", "album", "title", "cover_art_url"):
            assert data["source_state"]["metadata"][key] == REDACTED
        assert data["source_state"]["metadata"]["duration"] == 120
        assert data["source_state"]["stream_info"]["codec"] == "pcm"
        assert data["source_state"]["playing_state"] == "playing"
    else:
        assert data["source_state"] is None
    assert mock_config_entry.as_dict() == before_entry
    assert asdict(snapshot) == before_snapshot


async def test_diagnostics_before_initial_setup(hass):
    """Retrying entries have no runtime and must not expose configuration."""
    from pytest_homeassistant_custom_component.common import MockConfigEntry

    entry = MockConfigEntry(domain="devialet", data={"host": "private-host"})
    entry.add_to_hass(hass)
    report = await async_get_config_entry_diagnostics(hass, entry)
    assert report["entry_state"] == entry.state.value
    assert report["health"] == {"has_snapshot": False, "last_update_success": None}
    assert "private-host" not in str(report)
