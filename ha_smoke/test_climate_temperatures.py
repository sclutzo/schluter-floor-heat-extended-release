"""Exercise climate state and commands with real Core units and a fake thermostat."""

from datetime import UTC, datetime, timedelta
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "custom_components"))

from schluter_heat_extended import climate
from schluter_heat_extended.v_lib.thermostat import Thermostat

from homeassistant.components.climate.services import _async_service_temperature_set
from homeassistant.const import UnitOfTemperature
from homeassistant.core import ServiceCall
from homeassistant.exceptions import HomeAssistantError
from homeassistant.util.unit_system import METRIC_SYSTEM, US_CUSTOMARY_SYSTEM


class ClimateTemperatureTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.device = Thermostat(
            {
                "SerialNumber": "123",
                "Room": "Bath",
                "Temperature": 2000,
                "SetPointTemp": 2100,
                "MinTemp": 500,
                "MaxTemp": 4000,
            }
        )
        self.coordinator = SimpleNamespace(
            data={"123": self.device},
            last_update_success=True,
            async_request_refresh=AsyncMock(),
        )
        self.api = Mock()
        self.api.set_temperature.return_value = {"Success": True}
        self.entity = climate.SchluterThermostat(self.coordinator, "123", self.api)
        self.entity.hass = SimpleNamespace(
            data={},
            config=SimpleNamespace(units=US_CUSTOMARY_SYSTEM, time_zone="UTC"),
            async_add_executor_job=AsyncMock(side_effect=lambda fn, *args: fn(*args)),
        )

    def test_no_legacy_temperature_overrides(self):
        # Core supplies a compatibility shim until 2027.11, masking old overrides.
        for name in ("temperature_unit", "current_temperature", "target_temperature"):
            self.assertNotIn(name, vars(climate.SchluterThermostat))

    def test_native_readings_and_dashboard_state(self):
        entity = self.entity
        self.assertEqual(entity.native_temperature_unit, UnitOfTemperature.CELSIUS)
        self.assertEqual(entity.native_current_temperature, 20)
        self.assertEqual(entity.native_target_temperature, 21)
        self.assertEqual((entity.min_temp, entity.max_temp), (5, 40))
        for units, current, target in ((US_CUSTOMARY_SYSTEM, 68, 70), (METRIC_SYSTEM, 20, 21)):
            entity.hass.config.units = units
            # Core moved the displayed unit to capability attributes in 2026.12.
            state = {**entity.capability_attributes, **entity.state_attributes}
            self.assertEqual(state["current_temperature"], current)
            self.assertEqual(state["temperature"], target)
            self.assertEqual(state["temperature_unit"], units.temperature_unit)

    def test_raw_readings_and_unavailable_device(self):
        self.coordinator.data["123"] = SimpleNamespace(
            data={"CurrentTemp": 2250, "SetPointTemp": 2222}
        )
        self.assertEqual(self.entity.native_current_temperature, 22.5)
        self.assertEqual(self.entity.native_target_temperature, 22.22)
        self.coordinator.data.clear()
        self.assertIsNone(self.entity.native_current_temperature)
        self.assertIsNone(self.entity.native_target_temperature)

    async def test_standard_service_converts_once_and_confirms_refreshed_target(self):
        # A missing acknowledgement requires a matching setpoint after refresh.
        self.api.set_temperature.return_value = None

        def refresh():
            self.coordinator.data["123"] = Thermostat({"SetPointTemp": 2222})

        self.coordinator.async_request_refresh.side_effect = refresh
        call = ServiceCall(self.entity.hass, "climate", "set_temperature", {"temperature": 72})
        with patch.object(climate, "comfort_end_time", return_value="next") as end:
            with self.assertLogs(climate.__name__, level="WARNING") as logs:
                await _async_service_temperature_set(self.entity, call)
        end.assert_called_once_with(thermostat=self.device.data, time_zone="UTC")
        serial, value, duration, expiry = self.api.set_temperature.call_args.args
        self.assertEqual((serial, duration, expiry), ("123", None, "next"))
        self.assertAlmostEqual(value, (72 - 32) * 5 / 9)
        self.assertIn("refreshed target matches", logs.output[-1])

    async def test_temporary_override_preserves_expiry_and_converts_once(self):
        expiry = (datetime.now(UTC) + timedelta(hours=2)).replace(second=0, microsecond=0)
        self.device.set_point_temp = 2500
        for units, temperature in ((US_CUSTOMARY_SYSTEM, 77), (METRIC_SYSTEM, 25)):
            self.entity.hass.config.units = units
            await self.entity.async_set_temporary_temperature(temperature, expiry.isoformat())
            self.api.set_temperature.assert_called_once_with("123", 25.0, None, expiry)
            self.api.set_temperature.reset_mock()

    async def test_unconfirmed_setpoint(self):
        self.api.set_temperature.return_value = None
        with self.assertRaisesRegex(HomeAssistantError, "unconfirmed"):
            await self.entity.async_set_temperature(temperature=25, duration_minutes=45)
        self.api.set_temperature.assert_called_once_with("123", 25.0, 45, None)

    async def test_return_to_schedule_requires_refreshed_mode_without_ack(self):
        self.device.data.update(RegulationMode=2, VacationEnabled=False)
        self.api.return_to_schedule.return_value = None
        with self.assertRaisesRegex(HomeAssistantError, "unconfirmed"):
            await self.entity.async_return_to_schedule()
        self.api.return_to_schedule.assert_called_once_with("123", False)

        def refresh():
            self.device.data.update(RegulationMode=1)

        self.coordinator.async_request_refresh.side_effect = refresh
        await self.entity.async_return_to_schedule()
        self.assertFalse(self.entity.extra_state_attributes["override_active"])
