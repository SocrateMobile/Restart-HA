"""Config flow for Restart HA integration."""
from __future__ import annotations

import logging
from typing import Any
import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback

try:
    from homeassistant.config_entries import ConfigFlowResult
except ImportError:
    ConfigFlowResult = Any  # type: ignore[misc,assignment]

from .const import CONF_SHOW_SIDEBAR_PANEL, DOMAIN, NAME

_LOGGER = logging.getLogger(__name__)


class RestartHAConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Restart HA."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the initial step."""
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()

        if user_input is not None:
            return self.async_create_entry(title=NAME, data=user_input)

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({}),
        )

    @staticmethod
    @callback
    def async_get_options_flow(
        config_entry: config_entries.ConfigEntry,
    ) -> config_entries.OptionsFlow:
        """Create options flow handler."""
        return RestartHAOptionsFlow(config_entry)


class RestartHAOptionsFlow(config_entries.OptionsFlow):
    """Handle options flow for Restart HA."""

    def __init__(self, config_entry: config_entries.ConfigEntry | None = None) -> None:
        """Initialize options flow."""
        self._config_entry = config_entry

    @property
    def _entry(self) -> config_entries.ConfigEntry | None:
        """Return config entry safely across HA versions."""
        try:
            entry = super().config_entry
            if entry is not None:
                return entry
        except (AttributeError, KeyError, Exception):
            pass
        return self._config_entry

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Manage Restart HA options."""
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        entry = self._entry
        cur_panel = bool(
            entry.options.get(
                CONF_SHOW_SIDEBAR_PANEL,
                entry.data.get(CONF_SHOW_SIDEBAR_PANEL, True),
            )
            if entry
            else True
        )
        schema = vol.Schema(
            {
                vol.Optional(CONF_SHOW_SIDEBAR_PANEL, default=cur_panel): bool,
            }
        )
        return self.async_show_form(step_id="init", data_schema=schema)
