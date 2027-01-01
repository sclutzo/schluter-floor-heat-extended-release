# Schluter Floor Heat Extended

<p align="center">
  <img src="assets/logo.svg" alt="Schluter Floor Heat Extended — unofficial Home Assistant integration" width="700">
</p>

> **Unofficial beta.** This is an independent Home Assistant custom integration for Schluter DITRA-HEAT Wi-Fi thermostats. It is **not** made, endorsed, or supported by Schluter Systems or the Home Assistant project. Published beta versions can be installed using a Home Assistant Marketplace custom repository; this is not an official Marketplace catalog listing.

**Version:** [`1.1.0b3` (Beta 3)](RELEASE_NOTES_1.1.0b3.md)

**Home Assistant Core:** Minimum `2026.11.0` · Verified on `2026.11.0` and `2026.12.4`

**Integration domain:** `schluter_heat_extended`  
**Current testing:** One physical thermostat, with UI setup and per-device timezone selection. Multi-thermostat installations and other regional timezones have offline test coverage but have not been verified on additional physical devices.

## What's new in Beta 3

The integration now reports the current temperature, target, and unit through
Home Assistant's native climate properties. This fixes three startup warnings.
Temperatures still appear in your selected units, and existing dashboard cards,
automations, and service calls keep their current names. Beta 3 also fixes a
validation-library warning that could appear when the integration loaded first.

## Features

- Home Assistant **UI account login** and reauthentication; initial setup confirms each thermostat's timezone before completing installation, without a `secrets.yaml` login requirement
- Thermostat climate state, target temperature, heating/idle status and temporary comfort overrides
- Read and edit full weekly thermostat schedules, with server readback and conflict detection
- Next scheduled transition and return-to-schedule controls
- On-demand provider energy reports and forward-only hourly Recorder energy statistics
- Independent per-thermostat statistic IDs and explicit time zone configuration
- Optional **full-size and compact thermostat cards**, plus a **separate energy card**, all in [dashboard/](dashboard/README.md)

## Install or upgrade Beta 3

**Do not replace a working integration without first backing up Home Assistant, its Recorder database and any integration-specific state.** This is a beta release.

For a manual installation, copy only `custom_components/schluter_heat_extended/` to `/config/custom_components/schluter_heat_extended/`, validate configuration and restart Home Assistant Core. Then use **Settings → Devices & services → Add integration → Schluter Floor Heat Extended** and enter your Schluter account credentials in Home Assistant's UI. Assign and verify an **IANA time zone for each thermostat** in the integration's options before relying on hourly energy statistics.

Do **not** simultaneously enable the built-in `schluter:` integration or an older YAML configuration of `schluter_heat_extended:`. For a migration, preserve `/config/.storage/`, Recorder history and the original per-device external statistic ID; do not delete and re-add the integration simply to upgrade.

For a Marketplace or HACS installation, add this repository as a custom
integration repository, enable pre-releases, and choose `1.1.0b3`. Restart Core
after upgrading. Beta 2 users can keep their configuration entries,
dashboard resources, and Recorder history. See the [installation checklist](docs/MARKETPLACE_TEST_PLAN.md).

## Optional thermostat dashboards

The optional [dashboard instructions](dashboard/README.md) explain how to install the SVG/JavaScript assets under `/config/www/`, add the frontend resources, and configure the full-size or compact cards. The energy card is a separate component. These are sample dashboard definitions and require mapping the example `climate` entity to the thermostat installed on your system.

The dashboard files are **not installed automatically** by the integration.

## Tested behavior and limitations

Automated compatibility tests ran on Core `2026.11.0` and `2026.12.4`.
On Core `2026.12.4`, the climate fix passed manual testing on a physical
thermostat. After a Core restart, the active override and target persisted,
the seven-day schedule matched, and Recorder added new energy readings.
Pre-existing gaps in hourly history remain possible.

- Only one physical thermostat has been tested. Multi-device and non-U.S.-Eastern device behavior is still experimental and intentionally fails closed when hourly time mapping cannot be verified.
- External hourly statistics track forward from a persisted anchor. **No historical backfill is promised.** Ambiguous or DST-transition hours are not invented.
- The integration depends on an undocumented third-party cloud interface, which could change.
- Do not post credentials, session cookies, device serials, trace files or private Home Assistant configuration in public issues.

## License, upstream code and support

This project contains modifications based on the Apache-2.0 Home Assistant Core Schluter integration and the MIT-licensed `py-schluter` project. See [LICENSE](LICENSE), [NOTICE](NOTICE), and [LICENSES/](LICENSES/). Original project contributions use Apache-2.0. The separate artwork is an unofficial project design. Development and documentation included AI-assisted work; the maintainer remains responsible for reviewing, testing, licensing, and releasing the integration.

Use the [Issues](../../issues) page for reproducible reports. Include Home Assistant and integration version, redacted relevant logs and reproduction steps. **Never include secrets or serial numbers.**

[Release history](RELEASE_NOTES.md)
