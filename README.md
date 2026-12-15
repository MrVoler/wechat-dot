<img src="assets/icon-128.png" alt="微信 Dot" width="72" height="72">

# 微信 Dot

接入后，在微信里就能和你的 AI 助手聊天、交代任务，处理完在同一个私聊里收结果。

**[去官网看演示](https://voler.me/skills/wechat-dot/)** · [English](README.en.md)

## 能做什么？

- **在微信里问，回到原来的私聊。** 随手问个问题，或发一份会议记录请助手整理。能否收发文件取决于你使用的连接。
- **做完再提醒你。** 有些任务要等一会儿，处理完可以在微信提醒你。完成提醒默认开启，也可以单独关掉。
- **需要你确认时，提醒你回去审批。** 例如更新一份在线文档前，助手会告诉你该回哪个应用确认。微信提醒本身不会批准操作。

## 怎么开始？

**已有微信 Dot 插件权限？** 还没绑定时，按[接入指南](docs/install.md)在自己的可信绑定页扫码。连接在线后，在已绑定的微信私聊里发「请只回复：测试收到」。收到一条原路回复，就可以开始用。

**只想给已有的 Agent 加上这些规则？** [下载 Skill 1.0.3 ZIP](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip)，按[安装指南](docs/install.md#只安装-skill)导入。如果插件已经自带这个 Skill，不用装第二次。

这个仓库公开的是 Skill（告诉助手怎么回复和提醒的一套规则）。它**不包含可直接扫码安装的私有插件或桥接服务**，也不会替你登录、绑定微信或开通权限。没有已授权的微信连接，单装 Skill 不能收发消息。

## 更多资料

[使用与排查](docs/usage.md) · [隐私说明](docs/privacy.md) · [版本记录](CHANGELOG.md) · [下载校验](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip.sha256) · [接入其他 Agent](docs/usage.md#给接入方) · [打包流程](docs/releasing.md)

主分支可包含尚未打包的更新，已发布的 ZIP 保持不变。这是独立项目，不是微信或 OpenAI 的官方产品。规则、文档和打包工具采用 [MIT 许可](LICENSE)，项目图标仅用于展示，不适用 MIT。
