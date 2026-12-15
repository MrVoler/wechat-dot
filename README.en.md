<img src="assets/icon-128.png" alt="WeChat Dot" width="72" height="72">

# WeChat Dot

**[Project website and demo](https://voler.me/skills/wechat-dot/)** · [中文](README.md)

## Overview

Once connected, WeChat Dot lets you ask your AI assistant a question, give it a task, and get the result in the same private WeChat chat. You do not have to switch apps just to check what happened to a task.

This repository publishes the WeChat Dot Skill. It tells an assistant how to reply, when to send a notification, and what to do when an action needs approval. The WeChat connection requires a separately authorized private plugin and an online bridge service. Installing the Skill alone does not sign you in, link your account, or let you exchange messages.

## What it does

1. **Start a task in WeChat and get the result there.** After a meeting, send your notes and ask the assistant to list the action items, owners, and deadlines. Text replies go back to the same private chat. File support depends on your connection.
2. **Notify you when the work is done.** For tasks that take some time, you can check the result in WeChat after the assistant finishes. Completion notices are on by default. You can turn them off without affecting normal replies.
3. **Tell you when you need to approve something.** If updating a shared document requires approval, for example, the assistant tells you what needs approval and which app to return to. You still approve it in that app.

## Getting started

**If you already have access to the private plugin,** follow the [connection guide](docs/install.en.md) to link your account on your own trusted binding page. You do not need to scan again if you are already linked. Once the connection is online, send “Reply only: Test received” and check that the reply comes back in the same chat.

**If you only need the Skill,** [download the published 1.0.3 ZIP](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip) and follow the [installation guide](docs/install.en.md#installing-only-the-skill) for an assistant that supports Skills. Skip this step if your plugin already includes the Skill.

## Further reading

[Usage and troubleshooting](docs/usage.en.md) · [Privacy](docs/privacy.en.md) · [Release notes](CHANGELOG.md) · [Download checksum](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip.sha256) · [Connect another agent](docs/usage.en.md#for-adapter-developers) · [Packaging](docs/releasing.md)

The main branch may contain updates not yet packaged. Published ZIPs stay unchanged. WeChat Dot is an independent project, not an official WeChat or OpenAI product. The Skill, docs, and packaging tool use the [MIT License](LICENSE). The project icon is for display only and is not licensed under MIT.
