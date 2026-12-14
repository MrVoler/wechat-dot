# Installation and access

[Home](../README.en.md) · [中文](install.md)

**The plugin provides a connection. The Skill provides instructions.** Downloading the Skill does not connect you to WeChat or grant someone else’s plugin access.

## If you already have private plugin access

1. Confirm the plugin named 微信 Dot is available to your account and your own bridge is online. If it is unavailable, ask your operator about access. Do not borrow anyone’s invitation or session. This repository does not issue credentials.
2. Get a fresh QR code from your own trusted binding page. Scan it with your own WeChat account and check the details on your phone before confirming. Never send a QR code, verification code or confirmation link to an assistant.
3. Check the connection in the host. Reuse an existing binding and subscription. Only an authorized host should subscribe to `wechat.message.created`, once, when supported and required.
4. Send a harmless test message in your linked private chat. Verify that exactly one reply arrives, in that chat alone. A health response or a queue acknowledgement does not confirm phone delivery.

If the plugin already supplies `wechat-agent-bridge`, skip the standalone installation and see [Usage](usage.en.md).

## Installing only the Skill

Get the [version 1.0.3 Skill ZIP and checksum](https://github.com/MrVoler/wechat-dot/releases/tag/v1.0.3), not the automatically generated repository source archive. Review the [instructions](../skills/wechat-agent-bridge/SKILL.md) and [adapter contract](../skills/wechat-agent-bridge/references/agent-adapter.md), both preserved in their original Chinese.

Check the download on macOS or Linux:

```sh
shasum -a 256 -c wechat-agent-bridge-1.0.3.zip.sha256
unzip -l wechat-agent-bridge-1.0.3.zip
```

The ZIP contains one `wechat-agent-bridge/` folder with six files: `SKILL.md`, `references/agent-adapter.md`, `LICENSE`, `agents/openai.yaml`, `assets/icon.svg` and `assets/icon-512.png`. Keep the whole folder. Copying only `SKILL.md` omits the icon.

For a Codex project, first make sure the Skill is not already installed. Put the ZIP in the project root and run there:

```sh
mkdir -p .agents/skills
unzip -n wechat-agent-bridge-1.0.3.zip -d .agents/skills
```

Check `/skills` and reopen your host if needed. For other hosts, use their documented import process. See the [Agent Skills specification](https://agentskills.io/specification) and [OpenAI’s Skill guide](https://learn.chatgpt.com/docs/build-skills).

For a standalone 1.0.2 installation, extract to an empty directory first. Check that the original files match, then add `agents/` and `assets/` to that Skill folder. Do not overwrite custom files or edit a plugin installation.

Clients that support [OpenAI interface metadata](https://learn.chatgpt.com/docs/build-skills#optional-metadata) can show 微信 Dot and the bundled icon. Other hosts may just show the Skill name. This does not change a WeChat profile or an installed plugin.

## Read-only check

> Check only whether this session has loaded wechat-agent-bridge and has authorized tools for receiving WeChat messages, replying to the original event and checking delivery. Do not send a notification, change subscriptions or start binding.

If only the rules are available, the Skill is installed but WeChat is not connected. Your host and bridge operator must provide the connection separately.
