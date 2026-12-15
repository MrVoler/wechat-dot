<img src="assets/icon-128.png" alt="微信 Dot" width="72" height="72">

# 微信 Dot · WeChat Dot

[English](README.en.md) · [项目介绍](https://voler.me/skills/wechat-dot/) · [安装](docs/install.md) · [使用](docs/usage.md) · [隐私](docs/privacy.md)

让已接入微信的个人助理知道，**应该回复谁、什么时候提醒、哪些操作必须等你批准**。

比如你在微信里向助理发来一份文件，助理应在同一条私聊里回复。处理过程中需要权限，它先提醒你回原应用审批；交付完成后，再按你的偏好发一条简报。有可信的原会话链接时附上链接，没有就直说。

## 我该用哪一种？

| 你想做什么 | 需要什么 |
| --- | --- |
| 在微信里和自己的 Dot 对话 | 已获授权的**私有插件**、在线桥接服务和本人扫码绑定。这不是公开安装包。 |
| 让已有工具的 Agent 遵守同样的回复和提醒规则 | 下载 **Skill**，按宿主方式安装，并核对工具、事件、权限和送达状态。 |
| 给其他 Agent 开发适配器 | 阅读[适配契约](skills/wechat-agent-bridge/references/agent-adapter.md)，按宿主能力实现；不要让两个 Agent 同时消费同一消息。 |

## 下载已发布的 Skill 1.0.3

[下载 ZIP](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip) · [SHA-256](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip.sha256) · [版本记录](CHANGELOG.md)

主分支的未发布变更见[版本记录](CHANGELOG.md)，不会改写以上下载包。下载后先阅读 [SKILL.md](skills/wechat-agent-bridge/SKILL.md)。ZIP 包含规则、适配契约、许可证、[界面配置](skills/wechat-agent-bridge/agents/openai.yaml)和两份图标。支持该配置的客户端可显示「微信 Dot」头像。本包**没有微信登录、二维码服务、MCP 连接、私有安装地址或密钥**。未接入微信的环境可以阅读和核对规则，但不能仅凭此包收发消息。

在支持项目级 Skill 的 Codex 中，将解压后的 `wechat-agent-bridge/` 放到仓库的 `.agents/skills/`，再用 `/skills` 查看。已通过插件加载同名 Skill 时不要重复安装。[详细步骤与无发送自检 →](docs/install.md)

## 四条行为约定

- **只回本人原消息。** 短文本、分段长文和附件使用同一入站事件，实际能力以宿主为准。
- **即时消息不排在定时任务后面。** 审批、状态和互动消息无需等未来的预约时间；不改变原定时安排。
- **提醒不是批准，排队也不是送达。** 正式授权仍在原宿主完成；[排队、接口受理和手机收到](docs/usage.md#怎么看发送状态)是不同的状态。未知回执先查，不直接重发。
- **完成通知默认开启，可单独关闭。** 只在获授权、宿主可用且交付完成后触发，不重复发送已经在微信完整答复的同一轮。

> 记住，以后不要通过微信发送任务完成通知。

关闭完成通知不影响正常私聊或独立审批提醒。能否跨会话保存此偏好取决于宿主。[更多示例和限制 →](docs/usage.md)

## 给维护者

这是独立项目，不是微信或 OpenAI 的官方产品。仓库提供可移植规则、显示资源、文档和打包工具，不包含私有服务实现。请先阅读[隐私边界](docs/privacy.md)和[可复现打包流程](docs/releasing.md)。

规则、文档和打包工具按 [MIT](LICENSE) 许可发布。项目图标仅用于展示，不适用 MIT；第三方商标、私有插件和桥接服务不在许可范围内。
