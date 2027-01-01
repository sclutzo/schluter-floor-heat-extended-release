# Schluter Floor Heat Extended 1.1.0b3 (Beta 3)

This unofficial Home Assistant integration requires Core 2026.11.0 or newer.
Compatibility tests passed on Core 2026.11.0 and 2026.12.4. Schluter Systems
and Home Assistant do not sponsor or support this integration.

Beta 3 uses Home Assistant's native climate temperature properties. Existing
entity IDs, service names, thermostat schedules, and energy statistic IDs
are unchanged. For a Beta 2 upgrade, back up Home Assistant, update the
integration, and restart Core. Keep the existing configuration entry.

## Installation and Home Assistant login

1. Back up Home Assistant and Recorder before testing upgrades. Install this
   directory at `/config/custom_components/schluter_heat_extended/`.
2. For a **new UI-configured installation**, open **Settings → Devices &
   services → Add integration → Schluter Floor Heat Extended**.
3. Enter your Schluter account email and password in Home Assistant's login
   dialog. **Do not add a `schluter_heat_extended:` username/password block in
   `configuration.yaml`** for the UI version; it does not require `secrets.yaml`.
4. **During initial setup**, confirm the IANA timezone for every discovered
   thermostat. Home Assistant's timezone is suggested, not applied silently.
   An entry is created only after every thermostat has an explicitly selected
   timezone. Existing installations may change a device's zone via **Configure**.
   Unverified time zones deliberately pause hourly Recorder imports rather
   than manufacturing incorrectly timed measurements.
5. Verify the climate entity, schedule readback, and
   `schluter_heat_extended.get_energy_statistics_status`. Restart Home
   Assistant Core and recheck as part of a controlled upgrade.

## Upgrading from the legacy v1.0.2 YAML integration

Remove or comment out only the previous `schluter_heat_extended:` YAML account
block *after backing up the test Home Assistant instance*, then configure the
new integration through the UI. Do **not** simultaneously enable YAML and UI
versions or the upstream `schluter:` integration against the same thermostat.
Preserve `.storage` and Recorder; do not delete/recreate any energy-statistics
ledger or external statistic ID. Check the original statistic ID, tracking
start, and recorded intervals before and after an upgrade.

## Capabilities

- Discover supported Schluter Wi-Fi thermostats and expose climate entities.
- Retrieve and safely edit seven-day schedules with readback/conflict checks;
  temporarily override floor temperature and return to schedule.
- Report energy by day/week/month/year and publish per-device external Recorder
  energy statistics with IDs `schluter_heat_extended:energy_<serial>`.
- Configure an explicit time zone per discovered thermostat. Skip ambiguous
  or unmappable DST-transition hours.
- Inspect collector state via
  `schluter_heat_extended.get_energy_statistics_status`.

Optional full-size and compact dashboard cards and a **separate** energy card
are documented in the repository's `dashboard/README.md`. Dashboard JavaScript
and image assets are copied to `/config/www/` separately; installing the
integration does not overwrite existing dashboards.

## Release status and limitations

Manual testing on Core 2026.12.4 confirmed the compatibility fix with one
thermostat. The dashboard showed current and target temperatures after restart,
the weekly schedule matched, and Recorder preserved the existing energy series.
Multi-device and multi-zone hardware coverage remains limited. Cloud service
compatibility may change. Historical energy backfill is not guaranteed.

**Never commit account credentials, tokens, authentication caches, raw session
traces, or private thermostat identifiers.**

See the root `README.md`, `LICENSE`, and `NOTICE` for installation guidance,
limitations, license terms, and attributions.
