<p align="center">
  <img src="https://raw.githubusercontent.com/OMSociety/astrbot_plugin_flandora/main/logo.png" width="96" alt="Flandora 微信个人号适配器" />
</p>

<h1 align="center">Flandora 微信个人号适配器</h1>

<p align="center">AstrBot 平台适配器插件，配合 Flandora 微信桥接器使用</p>

<p align="center">
  <a href="https://github.com/OMSociety/astrbot_plugin_flandora/releases"><img src="https://img.shields.io/github/v/tag/OMSociety/astrbot_plugin_flandora?label=version&color=07C160" alt="版本"></a>
  <a href="https://github.com/AstrBotDevs/AstrBot"><img src="https://img.shields.io/badge/AstrBot-4.30.3+-4B8BBE" alt="AstrBot"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/OMSociety/astrbot_plugin_flandora?color=07C160" alt="License"></a>
  <a href="https://github.com/OMSociety/astrbot_plugin_flandora/stargazers"><img src="https://img.shields.io/github/stars/OMSociety/astrbot_plugin_flandora?color=07C160" alt="Stars"></a>
  <a href="https://github.com/OMSociety/astrbot_plugin_flandora/issues"><img src="https://img.shields.io/github/issues/OMSociety/astrbot_plugin_flandora?color=07C160" alt="Issues"></a>
</p>

<p align="center">
  <a href="#快速开始">快速开始</a> ·
  <a href="#flandora-侧配置">Flandora 侧配置</a> ·
  <a href="#已有微信接入的切换">已有微信接入的切换</a> ·
  <a href="#文档">文档</a> ·
  <a href="https://github.com/OMSociety/astrbot_plugin_flandora/issues">问题反馈</a>
</p>

本插件把 Flandora 桥接的微信个人号注册为 AstrBot 的独立平台。AstrBot 负责监听 OneBot v11 反向 WebSocket，Flandora 主动连接进来；消息收发复用 AstrBot 自带的 OneBot 适配器，不需要另装协议依赖。

## 快速开始

| 前置 | 要求 |
| --- | --- |
| AstrBot | 4.30.3 及以上 |
| Flandora | 1.3.0 及以上，在 Windows 10/11 上完成微信接入 |
| 连接方式 | Flandora 的 `ws_client` → AstrBot 的反向 WebSocket 服务端 |
| 默认地址 | `ws://127.0.0.1:7999/ws` |
| 消息格式 | `ob_message_format` 保持 `array` |

### 1. 准备 Flandora 并安装插件

从 [Flandora Releases](https://github.com/OMSociety/Flandora/releases) 安装或升级桥接器，在面板的“接入向导”中完成基础配置。需要接收图片时，再完成图片配置。

然后在 AstrBot 的插件安装页通过仓库地址安装，按提示重载插件；本插件没有插件级配置项。

```text
https://github.com/OMSociety/astrbot_plugin_flandora
```

### 2. 在 AstrBot 创建平台

进入“机器人”页，创建 `flandora` 平台。若列表显示平台 ID，选择 `flandora` 即可。

| 配置项 | 默认值 | 说明 |
| --- | --- | --- |
| 平台 ID | `flandora` | 消息事件中的平台名固定为 `flandora` |
| 反向 WebSocket 主机 | `127.0.0.1` | AstrBot 的监听地址 |
| 反向 WebSocket 端口 | `7999` | 与 Flandora 反向 WS 入口 URL 中的端口一致 |
| 反向 WebSocket 令牌 | 空 | 与 Flandora 节点的 `access_token` 一致 |

### 3. 配置 Flandora 节点

打开 Flandora 面板的“节点配置”，在“反向 WS”下新增并启用一个入口：

| 配置项 | 填写值 |
| --- | --- |
| `type` | `ws_client` |
| `url` | `ws://127.0.0.1:7999/ws`（端口与 AstrBot 一致，保留 `/ws`） |
| `role` | 接收动作并推送事件（`universal`） |
| `message_format` | 消息段数组（`array`） |
| `access_token` | 与 AstrBot 平台令牌完全一致；不校验时两边都留空 |

在弹窗中点击“更新草稿”，核对附件目录、通用设置和所有入口后，点击“节点配置”页的“保存”。然后回到 AstrBot 启用平台。

### 4. 验证接入

1. Flandora 面板中的节点显示已连接；
2. AstrBot 日志出现 `aiocqhttp(OneBot v11) 适配器已连接。`；
3. 用另一个微信号发送测试消息；
4. 确认 AstrBot 收到 `flandora` 平台事件，且回复能返回微信。

## Flandora 侧配置

| 项目 | 同机部署 | 跨机部署 |
| --- | --- | --- |
| AstrBot 监听地址 | `127.0.0.1` | 按网络情况设置，并配置防火墙和访问令牌 |
| Flandora 节点 URL | `ws://127.0.0.1:7999/ws` | 改为 AstrBot 主机可达的地址，例如 `ws://192.168.1.10:7999/ws` |
| `ob_message_format` | `array` | `array` |
| 令牌 | 两边相同或同时留空 | 必须设置高强度令牌，不要无鉴权暴露公网 |

Flandora 管理面板继续独立使用，默认地址为 `http://127.0.0.1:4950`；本插件不内嵌面板，也不提供额外的 Web API。

## 已有微信接入的切换

如果微信已通过 `aiocqhttp` 接入同一个 AstrBot，不要再添加第二个 Flandora `ws_client` 节点，否则同一消息可能被两个平台重复处理或回复。

在同一 AstrBot 实例内切换时：

1. 备份 `data/cmd_config.json`；
2. 保留原平台 ID、端口、令牌和会话绑定；
3. 只把该平台的 `type` 从 `aiocqhttp` 改为 `flandora`；
4. 重启 AstrBot 并验证连接。

平台 ID 不变时，现有会话绑定和插件数据无需复制；LivingMemory 等插件会继续使用 `data/plugin_data` 中的原有记录。迁移到另一 AstrBot 实例或另一台电脑则属于单独的数据迁移工作，不能用只改 `type` 代替完整备份与迁移。

## 已知限制

- 创建机器人列表可能显示稳定平台 ID `flandora`；中文“微信个人号”显示名需要宿主前端支持，插件不会通过重复注册来绕过。
- 最近会话、历史翻页和聊天记录卡片展开是 Flandora 的按需查询能力，本插件不会自动读取这些内容。
- 发送确认只表示 Flandora 在本机微信中确认了发送，不是对方的送达回执。结果不明时，先核对微信会话再决定是否重发。
- 消息类型与限制由 Flandora 和 AstrBot 原生适配器共同决定，详见 Flandora 的[协议说明](https://github.com/OMSociety/Flandora/blob/main/docs/protocol.md)、[AstrBot 接入指南](https://github.com/OMSociety/Flandora/blob/main/docs/astrbot.md)与[已知限制](https://github.com/OMSociety/Flandora/blob/main/docs/limitations.md)。

## 文档

| 想看什么 | 去哪 |
| --- | --- |
| Flandora 安装、取钥向导与面板使用 | [Flandora 使用说明](https://github.com/OMSociety/Flandora#快速开始) |
| 节点、端口、令牌与消息格式 | [Flandora 配置说明](https://github.com/OMSociety/Flandora/blob/main/docs/config.md) |
| 微信标识、消息段与动作支持范围 | [Flandora 协议说明](https://github.com/OMSociety/Flandora/blob/main/docs/protocol.md) |
| AstrBot 原生 OneBot 接入能力边界 | [Flandora 的 AstrBot 接入指南](https://github.com/OMSociety/Flandora/blob/main/docs/astrbot.md) |
| 暂不支持或受限的微信能力 | [Flandora 已知限制](https://github.com/OMSociety/Flandora/blob/main/docs/limitations.md) |
| 插件图标来源与第三方许可 | [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) |

## 使用边界与许可

请只接入自己有权使用的微信账号。微信 PC 客户端自动化存在账号限制或封禁风险，且可能受微信版本变化影响；使用风险由使用者自行承担，详见 [Flandora 使用边界](https://github.com/OMSociety/Flandora#使用边界与许可)。

本插件使用 [MIT](LICENSE) 许可证，不隶属于腾讯 / 微信或 AstrBot 官方。

## 鸣谢与致谢

- [Flandora](https://github.com/OMSociety/Flandora)：面向微信 PC 客户端的 Windows 桥接程序
- [AstrBot](https://github.com/AstrBotDevs/AstrBot)：提供平台适配器与 OneBot v11 消息处理链
- [OneBot v11](https://github.com/botuniverse/onebot-11)：事件与动作遵循的协议规范
