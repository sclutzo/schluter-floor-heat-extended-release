# Schluter Floor Heat Extended 1.1.0b3 (Beta 3)

This prerelease fixes Home Assistant climate compatibility for Schluter floor
thermostats. The minimum supported Core version remains **2026.11.0**.

## What changed

- The climate entity now reports Celsius through `native_temperature_unit`,
  `native_current_temperature`, and `native_target_temperature`. This resolves
  the three climate property deprecations scheduled for removal in Core 2027.11.
- Standard temperature commands use Core's conversion. Temporary overrides
  convert the displayed value to Celsius once. The integration compares the
  refreshed target with the requested setpoint in Celsius.
- Configuration validation uses Core's validation library directly. This
  resolves the Voluptuous import-order warning when the integration loads first.

## Compatibility checks

- **Core 2026.11.0 and 2026.12.4** passed the integration tests on Python 3.14.
  Tests cover Celsius and Fahrenheit display, missing readings, temporary
  override expiry, command confirmation, and return to schedule.
- **Core 2026.12.4 on Home Assistant OS 19.0** passed manual testing with one
  physical thermostat. After a Core restart, the active override and target
  persisted, the weekly schedule matched, and Recorder retained the energy
  series and added readings. The dashboard displayed both temperatures and
  energy history. The three climate warnings were absent from startup logs.

## Upgrading from Beta 2

Back up Home Assistant and Recorder, select prerelease `1.1.0b3` in the custom
repository, and restart Core after updating. Keep the existing integration
entry and dashboard resources. No entity, service, or statistics migration
is required. Avoid deleting and re-adding the integration.

The integration still uses the Schluter cloud service. This update does not
backfill missing energy history. Hardware testing remains limited to one
thermostat. This is an unofficial beta.
