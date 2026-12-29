# Devialet for Home Assistant

![Devialet for Home Assistant](assets/homeassistant-devialet-social.png)

[![Marketplace Catalog](https://img.shields.io/badge/Marketplace-Catalog-41BDF5.svg?style=for-the-badge)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=EvotecIT&repository=homeassistant-devialet&category=integration)
[![CI](https://img.shields.io/github/actions/workflow/status/EvotecIT/homeassistant-devialet/validate.yml?branch=main&style=for-the-badge&label=CI)](https://github.com/EvotecIT/homeassistant-devialet/actions/workflows/validate.yml)
[![License](https://img.shields.io/github/license/EvotecIT/homeassistant-devialet?style=for-the-badge)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/EvotecIT/homeassistant-devialet?style=for-the-badge)](https://github.com/EvotecIT/homeassistant-devialet/stargazers)

Control your Devialet speakers and the Dione soundbar from Home Assistant over
your home network, with no cloud account. Change volume and input, switch night
mode for late films, and tune Dione's settings from Home Assistant.

## What you get

- **Everyday control:** volume, mute, input, playback, and power off.
- **Dione settings:** night mode, sound rendering mode, LEDs, and auto power-off.
- **Make the speaker discoverable over Bluetooth** from Home Assistant, plus
  optional diagnostics.
- **Found automatically** on your network.

**Devices:** tested on the Dione. Other Devialet speakers work when they offer
the same local control, but may not have every Dione setting. See
[device support](docs/device-support.md).

Requires **Home Assistant 2026.7.2 or newer**. Update Home Assistant itself
before you install.

## Installation

This custom integration uses the same `devialet` domain as Home Assistant's
[built-in Devialet integration](https://www.home-assistant.io/integrations/devialet/).
While `custom_components/devialet` is installed, Home Assistant loads this
implementation for Devialet entries. The two implementations cannot run side by
side on the same Home Assistant instance.

Back up Home Assistant before switching implementations. Existing entries and
entity IDs are not a qualified migration path between the built-in integration
and this custom integration. See [removal and switching](docs/configuration.md#remove-the-integration)
before changing which implementation is installed.

### Home Assistant 2026.11 and newer

[![Open this repository in the Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=EvotecIT&repository=homeassistant-devialet&category=integration)

1. Open **Settings → Marketplace** and search for **Devialet**.
2. Open the project and select **Install**.
3. Continue into the **Devialet** setup flow.

If the project is missing from your catalog, choose **Add from link** and enter
`https://github.com/EvotecIT/homeassistant-devialet`. Adding a custom repository
requires a GitHub connection.

A first installation can open setup without a restart. For updates, follow the
restart prompt shown by Home Assistant.

Existing HACS installations migrate automatically when Home Assistant upgrades
to 2026.11. The repository metadata remains in `hacs.json`.

### Home Assistant 2026.10 and older: HACS

[![Open this repository in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=EvotecIT&repository=homeassistant-devialet&category=integration)

1. Open the repository with the button above. Alternatively, in HACS choose
   **Custom repositories**, add `https://github.com/EvotecIT/homeassistant-devialet`,
   and select **Integration**.
2. Download **Devialet** and restart Home Assistant.
3. Open **Settings → Devices & services → Add integration**, then choose
   **Devialet**.

### Manual

1. Download the repository and copy `custom_components/devialet` into your
   Home Assistant `config/custom_components` directory.
2. Restart Home Assistant.
3. Add **Devialet** from **Settings → Devices & services**.

## Configuration

Accept a discovered device or enter its host/IP address and local API port.
The default port is **80**. Home Assistant must be able to reach the speaker
on your local network.

Open the device page to find the media player and supported settings. Use
**Configure** to adjust polling and optional setting sensors, or **Reconfigure**
to update the network address.

When no source is active, the media player reports **Idle**. Volume and source
details are unavailable until the speaker reports them; system controls such as
night mode, auto power off, and Bluetooth pairing remain available. A network
outage or an unexpected API error still marks the device unavailable.

## Documentation

| I want to… | Guide |
| --- | --- |
| Check model support and limitations | [Device support](docs/device-support.md) |
| Configure the device or troubleshoot connectivity | [Configuration](docs/configuration.md) |
| Automate playback, volume, or settings | [Automations](docs/automations.md) |
| Use Devialet from Python | [Python library](docs/python-library.md) |
| Contribute or investigate a device | [Development](docs/development.md) · [Open work](docs/feature-checklist.md) |

## Screenshots

![Devialet integration overview](assets/devialet-overview.png)

## Support

[Report an issue](https://github.com/EvotecIT/homeassistant-devialet/issues)
with the model, firmware, integration version, and the action that failed.
Download diagnostics and review attachments for personal information before
posting. Include whether the same operation works in the vendor app.

## Sponsor

Support development and maintenance through
[GitHub Sponsors](https://github.com/sponsors/PrzemyslawKlys).
Sponsorship is optional; these projects remain open source.

## More for your Home Assistant home

Other integrations and dashboards we maintain:

- [Dreame & MOVA mowers](https://github.com/EvotecIT/homeassistant-dreamelawnmower) — Mowing controls, maps, schedules, and supported cameras.
- [Lawn Mower Card](https://github.com/EvotecIT/lovelace-lawn-mower-card) — A dashboard for mower state, maps, and controls.
- [KEF](https://github.com/EvotecIT/homeassistant-kef) — Local control for modern and legacy speaker families.
- [Siegenia](https://github.com/EvotecIT/homeassistant-siegenia) — Local control for supported window controllers.
- [EasyControlX](https://github.com/EvotecIT/homeassistant-easycontrolx) — Connect supported Windows and macOS hosts.
- [Waste Pickup Planner](https://github.com/EvotecIT/lovelace-waste-pickup-planner) — Waste collection dates, bin overviews, cards, and badges.

For a native app connected to the same Home Assistant setup:

- [CasaRay](https://casaray.dev/) — rooms, devices, cameras, and home activity on
  iPhone, iPad, and Mac.
- [Tactra Remote](https://tactra.dev/) — media players, speakers, and TV controls
  on iPhone, iPad, Apple Watch, and Mac.

Neither app is required to use this project.

### Support diagnostics

Download diagnostics from the integration entry before reloading. The report shows
software versions, the effective polling interval and the last update result. A cached
snapshot can outlive a failed update. Error details are limited to the exception type.
Review the report before sharing it.
