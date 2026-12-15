<img src="assets/icon-128.png" alt="WeChat Dot" width="72" height="72">

# WeChat Dot · 微信 Dot

[中文](README.md) · [Project site](https://voler.me/skills/wechat-dot/) · [Installation](docs/install.en.md) · [Usage](docs/usage.en.md) · [Privacy](docs/privacy.en.md)

A portable set of instructions for an assistant that **already has authorized WeChat access**. It tells the assistant whom to reply to, when to notify you and which actions still need your approval.

For example, send a file from a linked private chat. The assistant should reply to that message, direct you back to the host if approval is needed, and send a brief completion notice if enabled. It should include a link to the original conversation only when that link is available and trustworthy.

## Which part do you need?

| Goal | Requirement |
| --- | --- |
| Talk to your own Dot in WeChat | Access to the **private plugin**, an online bridge and a personal QR binding. The plugin is not distributed here. |
| Apply the same rules to an existing assistant | Install the **Skill**, then check the host’s tools, event subscriptions, permissions and delivery states. |
| Build an adapter for another host | Read the [adapter contract in Chinese](skills/wechat-agent-bridge/references/agent-adapter.md). Keep only one consumer responsible for a given event. |

## Download the released Skill 1.0.3

[ZIP](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip) · [SHA-256](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip.sha256) · [Release notes](CHANGELOG.md)

For source changes not yet packaged, see the [release notes](CHANGELOG.md). The published archive is unchanged. Review the [original Chinese instructions](skills/wechat-agent-bridge/SKILL.md). The archive includes the rules, adapter contract, license, [interface metadata](skills/wechat-agent-bridge/agents/openai.yaml) and two versions of the project icon. Compatible clients can display the WeChat Dot icon. It does **not** grant access, perform WeChat login, generate QR codes, register an MCP connection, or include any private installation links or credentials.

For a Codex project, put the extracted `wechat-agent-bridge/` directory under `.agents/skills/` and check `/skills`. Skip this if the plugin already provides this Skill. [Installation and a read-only check →](docs/install.en.md)

## What the rules cover

- Reply to the linked person through the original event. Text, multipart replies and attachments depend on the actual tools.
- Keep immediate notifications separate from future schedules without rescheduling existing tasks.
- Treat approval reminders as reminders only. Formal approval stays in the original host. [Queueing, provider acceptance and handset delivery](docs/usage.en.md#reading-send-status) are different; check an unknown result rather than resending.
- Send one completion notice by default, subject to authorization and host support. Do not duplicate a completed WeChat reply.

> Remember: stop sending task completion notices to me through WeChat.

This preference does not disable replies or independent approval reminders. Lasting preferences depend on host support. [Examples and limitations →](docs/usage.en.md)

## Project scope

An independent project, not an official product of WeChat or OpenAI. The repository contains the Skill, display assets, documentation and packaging utility, not a private bridge implementation. See [privacy](docs/privacy.en.md) and the [reproducible release process](docs/releasing.md).

The Skill, docs and packaging script use the [MIT License](LICENSE). The icon is for project display only and is not under MIT. Third-party marks, the private plugin and the bridge service are excluded.
