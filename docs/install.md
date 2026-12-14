# 安装与接入

[返回首页](../README.md) · [English](install.en.md)

先分清两件事：**插件提供连接，Skill 提供行为规则。** 下载 Skill 不会建立微信会话，也不会让你获得别人的插件权限。

## 已经获准使用私有插件

1. 在宿主中确认「微信 Dot」已对你的账号开放、授权对象正确，并确认你有自己的在线桥接服务。没有入口就先向你的运营方确认资格，不要尝试复用别人的邀请或会话。公开仓库不办理授权。
2. 仅在你的可信绑定页上获取当次二维码。用本人微信扫码，核对手机上显示的对象再确认。不要把二维码、验证码或确认链接交给 Agent。
3. 在宿主中核对连接状态。已有本人绑定时不要重绑；已有消息事件订阅时不要再建一份。新接入时由获授权的宿主按实际能力订阅一次 `wechat.message.created`。
4. 在已绑定的本人私聊发送一条不含隐私的测试消息。确认只收到一条回复，且没有发往其他会话。健康检查或队列受理不能证明手机收到了消息。

如果插件已带有 `wechat-agent-bridge`，可以直接阅读[使用指南](usage.md)，不需要再导入同名 Skill。

## 只安装 Skill

下载 [1.0.3 的 Skill ZIP 和同名校验文件](https://github.com/MrVoler/wechat-dot/releases/tag/v1.0.3)，不要把 GitHub 自动生成的整个仓库源码压缩包当作 Skill。先阅读[规则](../skills/wechat-agent-bridge/SKILL.md)和[适配契约](../skills/wechat-agent-bridge/references/agent-adapter.md)。

在 macOS 或 Linux 上，从下载目录执行：

```sh
shasum -a 256 -c wechat-agent-bridge-1.0.3.zip.sha256
unzip -l wechat-agent-bridge-1.0.3.zip
```

完整保留这六个文件及原有目录，单独复制 `SKILL.md` 不会带上头像：

```text
wechat-agent-bridge/
├── LICENSE
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   ├── icon.svg
│   └── icon-512.png
└── references/
    └── agent-adapter.md
```

以 Codex 项目为例，在项目根目录确认没有同名 Skill 后，将 ZIP 放在当前目录，运行：

```sh
mkdir -p .agents/skills
unzip -n wechat-agent-bridge-1.0.3.zip -d .agents/skills
```

运行 `/skills` 查看，必要时重新打开宿主。其他平台按自身文档选择文件夹或 ZIP 导入；没有本地 Skill 入口时，不要将文件上传至陌生服务。参考 [Agent Skills 目录规范](https://agentskills.io/specification)和 [OpenAI 的 Skill 指南](https://learn.chatgpt.com/docs/build-skills)。

如果已经装了独立版 1.0.2，可先在空目录解压并核对旧版文件未改动，再把新增的 `agents/` 和 `assets/` 放入原 Skill 目录。不要覆盖自己的同名文件，也不要改插件安装目录。

支持 [OpenAI 界面元数据](https://learn.chatgpt.com/docs/build-skills#optional-metadata)的客户端可显示「微信 Dot」及本地图标。其他宿主可能只显示规则名称。这不会改变你的微信头像或已安装插件。

## 不发消息的检查

> 只检查当前会话是否加载 wechat-agent-bridge，以及是否已具备授权的微信收件、原路回复和状态查询工具。不要发送通知、修改订阅或发起绑定。

如果只能读到规则，说明安装了 Skill，但还没有打通微信。连接需要由你的宿主和有权限的桥接端另行提供。
