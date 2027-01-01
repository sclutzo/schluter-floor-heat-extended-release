# Compatibility testing

Use a dedicated test installation and a verified backup for manual checks.
Keep hostnames, connection instructions, and thermostat identifiers private.

## Beta 3 baseline

The climate fix was tested against Home Assistant Core `2026.11.0` and
`2026.12.4`. The native climate properties return device readings in Celsius.
Core converts standard service requests and dashboard state. The temporary
override service handles display units itself, and command confirmation compares
the refreshed target in Celsius.

The pre-upgrade integration matched Git tag `1.1.0b2`. A manual test of the
compatibility changes on Core `2026.12.4` confirmed the active override,
schedule readback, dashboard temperatures, and Recorder continuity across a
Core restart. Track pre-existing energy gaps separately from upgrade results.

## Reproducing compatibility checks

1. Run the offline Python tests and JavaScript dashboard checks in
   [offline validation](../.github/workflows/offline-validation.yml).
2. Use a separate Python 3.14 virtual environment for each Core version in the
   [compatibility matrix](../.github/workflows/ha-2026-11-smoke.yml). Install
   the pinned `homeassistant` package, then run the following from the root.

   ```sh
   python -W error::RuntimeWarning -m unittest discover -s ha_smoke -p 'test_*.py' -v
   ```

3. Check the release manifest, Git tag, and release notes for the same version.
   Confirm the integration loads without climate temperature deprecations or
   validation import-order warnings.
4. Record live checks separately from simulated tests. Verify the test target,
   back up the integration, and obtain approval before deployment or restart.
