"""Flandora's OneBot v11 platform adapter for AstrBot."""

from astrbot.api.platform import register_platform_adapter
from astrbot.core.platform.sources.aiocqhttp.aiocqhttp_platform_adapter import (
    AiocqhttpAdapter,
)

from .adapter_config import (
    ADAPTER_DESCRIPTION,
    ADAPTER_DISPLAY_NAME,
    ADAPTER_I18N_RESOURCES,
    ADAPTER_ID,
    CONFIG_METADATA,
    DEFAULT_CONFIG,
    register_onebot_alias,
)

register_onebot_alias()


@register_platform_adapter(
    ADAPTER_ID,
    ADAPTER_DESCRIPTION,
    default_config_tmpl=DEFAULT_CONFIG,
    adapter_display_name=ADAPTER_DISPLAY_NAME,
    logo_path="logo.png",
    support_streaming_message=False,
    i18n_resources=ADAPTER_I18N_RESOURCES,
    config_metadata=CONFIG_METADATA,
)
class FlandoraAdapter(AiocqhttpAdapter):
    """Connect AstrBot to Flandora through its OneBot v11 client entry."""

    def __init__(self, platform_config, platform_settings, event_queue) -> None:
        super().__init__(platform_config, platform_settings, event_queue)
        self.bot.import_name = ADAPTER_ID
        self.metadata.name = ADAPTER_ID
        self.metadata.description = ADAPTER_DESCRIPTION
