<img src="assets/icon-128.png" alt="微信 Dot" width="72" height="72">

# 微信 Dot 项目说明

**[项目官网｜查看功能演示](https://voler.me/skills/wechat-dot/)** · [English](README.en.md)

## 一、项目概况

微信 Dot 是一个把 AI 助手接入微信私聊的项目。接入后，用户可以直接在微信里提问、交办任务，并在原来的私聊中查看回复和处理结果。

本仓库公开的是微信 Dot Skill，内容包括助手如何回复消息、何时发送提醒，以及遇到需要授权的操作时如何处理。微信连接由另行授权的私有插件和在线桥接服务提供，单独安装 Skill 不能登录、绑定微信或收发消息。

## 二、主要功能

**（一）在微信中发起任务并接收结果。** 例如，会后把会议记录发给助手，请它列出待办事项、负责人和截止时间。文字回复会发回原来的私聊；能否收发文件，取决于当前连接支持的功能。

**（二）在任务完成后发送提醒。** 有些任务不能立即完成，例如整理一份较长的材料。助手可以在处理完成后通过微信发一条通知，用户不必一直等在对话里。完成提醒默认开启，也可以单独关闭，不影响日常问答。

**（三）在需要授权时提醒本人确认。** 例如，更新共享文档前如果需要审批，助手会在微信里说明待确认的事项和应返回的应用。正式审批仍在原应用完成。

## 三、使用方法

**已获得私有插件权限的用户**，可按[接入指南](docs/install.md)在自己的可信页面扫码绑定；已经绑定的用户无须重新扫码。连接在线后，可在已绑定的微信私聊里发送「请只回复：测试收到」，确认回复回到同一个私聊。

**只需使用 Skill 的用户**，可[下载已发布的 1.0.3 ZIP](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip)，按[安装指南](docs/install.md#只安装-skill)导入支持 Skill 的助手。插件已自带同名 Skill 时，无须重复安装。

## 四、相关资料

[使用与排查](docs/usage.md) · [隐私说明](docs/privacy.md) · [版本记录](CHANGELOG.md) · [下载校验](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip.sha256) · [接入其他 Agent](docs/usage.md#给接入方) · [打包流程](docs/releasing.md)

主分支可能含有尚未打包的更新，已发布的 ZIP 保持不变。微信 Dot 是独立项目，不是微信或 OpenAI 的官方产品。规则、文档和打包工具采用 [MIT 许可](LICENSE)；项目图标仅用于展示，不适用 MIT。
