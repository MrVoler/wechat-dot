<img src="assets/icon-128.png" alt="WeChat Dot" width="72" height="72">

# WeChat Dot

Once connected, you can chat with your AI assistant, give it tasks, and get the results in the same private WeChat chat.

**[See it in action on the project website](https://voler.me/skills/wechat-dot/)** · [中文](README.md)

## What can I do with it?

- **Ask in WeChat and get a reply in the same chat.** Ask a quick question or send meeting notes for your assistant to summarize. Whether you can send or receive files depends on your connection.
- **Get a heads-up when the work is done.** If a task takes a while, your assistant can notify you in WeChat when it finishes. Completion notices are on by default and can be turned off separately.
- **Know when something needs your approval.** Before updating an online document, for example, the assistant can point you to the app where you need to approve the change. The WeChat reminder itself does not approve anything.

## How do I start?

**Already have access to the WeChat Dot plugin?** If you have not linked your account yet, follow the [connection guide](docs/install.en.md) to scan the QR code on your own trusted binding page. Once the connection is online, send “Reply only: Test received” in your linked WeChat chat. When one reply comes back in the same chat, you are ready to go.

**Just want to add these rules to an assistant you already use?** [Download the Skill 1.0.3 ZIP](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip) and follow the [installation guide](docs/install.en.md#installing-only-the-skill). Skip this step if your plugin already includes the Skill.

This repository publishes the Skill: instructions that tell an assistant how to reply and notify you. It **does not include the private plugin or bridge service**, and it cannot sign you in, link your WeChat account, or grant you access. The Skill alone cannot send or receive messages without an authorized WeChat connection.

## More information

[Usage and troubleshooting](docs/usage.en.md) · [Privacy](docs/privacy.en.md) · [Release notes](CHANGELOG.md) · [Download checksum](https://github.com/MrVoler/wechat-dot/releases/download/v1.0.3/wechat-agent-bridge-1.0.3.zip.sha256) · [Connect another agent](docs/usage.en.md#for-adapter-developers) · [Packaging](docs/releasing.md)

The main branch may contain updates not yet packaged. Published ZIPs stay unchanged. WeChat Dot is an independent project, not an official WeChat or OpenAI product. The Skill, docs, and packaging tool use the [MIT License](LICENSE). The project icon is for display only and is not licensed under MIT.
