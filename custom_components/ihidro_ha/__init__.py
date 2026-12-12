"""iHidro HA one-shot diagnostic build; no persistent integration setup."""


async def async_setup(hass, config):
    return True


async def async_setup_entry(hass, entry):
    # Never activate a previous experimental entry in this diagnostic build.
    return False
