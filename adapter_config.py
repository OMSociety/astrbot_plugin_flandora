"""Flandora platform adapter constants.

The adapter keeps ``flandora`` as its runtime platform type. AstrBot resolves
platform filters by that type, so it must be registered as OneBot v11.
"""

ADAPTER_ID = "flandora"
ADAPTER_DISPLAY_NAME = "微信个人号"
ADAPTER_DESCRIPTION = "通过 Flandora 桥接器接入微信个人号（OneBot v11 反向 WebSocket）"

DEFAULT_CONFIG = {
    "id": ADAPTER_ID,
    "ws_reverse_host": "127.0.0.1",
    "ws_reverse_port": 7999,
    "ws_reverse_token": "",
}

CONFIG_METADATA = {
    "ws_reverse_host": {
        "description": "反向 WebSocket 监听地址",
        "type": "string",
        "hint": (
            "Flandora 与 AstrBot 在同一台机器时保持 127.0.0.1；跨机器连接改为 0.0.0.0 并设置令牌。"
        ),
    },
    "ws_reverse_port": {
        "description": "反向 WebSocket 监听端口",
        "type": "int",
        "hint": "Flandora 的 ws_client 入口填写 ws://<AstrBot 地址>:<此端口>/ws。",
    },
    "ws_reverse_token": {
        "description": "反向 WebSocket 访问令牌",
        "type": "string",
        "hint": "必须与 Flandora OneBot 入口的 access_token 一致；不校验时两边都留空。",
        "secret": True,
    },
}

ADAPTER_I18N_RESOURCES = {
    "zh-CN": {
        "ws_reverse_host": {
            "description": "反向 WebSocket 监听地址",
            "hint": (
                "Flandora 与 AstrBot 在同一台机器时保持 127.0.0.1；"
                "跨机器连接改为 0.0.0.0 并设置令牌。"
            ),
        },
        "ws_reverse_port": {
            "description": "反向 WebSocket 监听端口",
            "hint": "Flandora 的 ws_client 入口填写 ws://<AstrBot 地址>:<此端口>/ws。",
        },
        "ws_reverse_token": {
            "description": "反向 WebSocket 访问令牌",
            "hint": "必须与 Flandora OneBot 入口的 access_token 一致；不校验时两边都留空。",
        },
    },
    "en-US": {
        "ws_reverse_host": {
            "description": "Reverse WebSocket listen address",
            "hint": (
                "Keep 127.0.0.1 when Flandora and AstrBot share a machine. "
                "Use 0.0.0.0 with a token for remote bridges."
            ),
        },
        "ws_reverse_port": {
            "description": "Reverse WebSocket listen port",
            "hint": "Set Flandora's ws_client URL to ws://<AstrBot host>:<this port>/ws.",
        },
        "ws_reverse_token": {
            "description": "Reverse WebSocket access token",
            "hint": (
                "Must match the access_token of the Flandora OneBot entry. "
                "Leave both empty when authentication is disabled."
            ),
        },
    },
}


def register_onebot_alias() -> None:
    """Expose ``flandora`` as OneBot v11 to AstrBot's platform filters.

    Platform filters consult ``ADAPTER_NAME_2_TYPE`` at event time. A foreign
    mapping is left untouched so a naming conflict cannot silently redirect
    another adapter.
    """
    from astrbot.api import logger
    from astrbot.core.star.filter.platform_adapter_type import (
        ADAPTER_NAME_2_TYPE,
        PlatformAdapterType,
    )

    current = ADAPTER_NAME_2_TYPE.get(ADAPTER_ID)
    if current is not None and current is not PlatformAdapterType.AIOCQHTTP:
        logger.warning(
            "平台类型 %s 已被映射为 %s，跳过 OneBot v11 别名注册",
            ADAPTER_ID,
            current,
        )
        return
    ADAPTER_NAME_2_TYPE[ADAPTER_ID] = PlatformAdapterType.AIOCQHTTP
