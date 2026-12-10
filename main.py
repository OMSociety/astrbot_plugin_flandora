"""Flandora WeChat personal account adapter plugin."""

from astrbot.api.star import Star

from . import adapter as _adapter  # noqa: F401  # Registers the platform adapter.
from .adapter_config import register_onebot_alias


class FlandoraPlugin(Star):
    """Expose the Flandora platform adapter."""

    async def initialize(self) -> None:
        """Register the OneBot v11 platform alias."""
        register_onebot_alias()


__all__ = ["FlandoraPlugin"]
