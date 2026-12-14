# Usage and troubleshooting

[Home](../README.en.md) · [中文](usage.md) · [Installation](install.en.md)

## Start with a harmless message

In your own linked chat, try:

> Reply “Test received” to this message only. Do not forward it or send a separate completion notice.

Expect exactly one reply in the same chat. If it does not arrive, check binding, bridge availability, the event subscription and delivery status. A queued notice is not a delivery receipt. Check the existing request before retrying.

## Three common situations

- **Replies:** Multipart text and attachment handling depend on the host’s actual tools. One incoming event must stay in one reply chain.
- **Approvals:** The reminder identifies the operation, reason, impact and official confirmation step. Receiving a message does not authorize the action. Approve it only in the original host.
- **Completion:** Enabled by default, but only for an authorized and linked account in a capable host. Notify after verified delivery, not while planning, awaiting approval or reporting failure. Skip duplicate alerts when WeChat already received the full reply.

Immediate messages should not wait for scheduled tasks. Changing a queued notice does not reschedule its underlying task or recall a delivered message.

## Change your preferences

> Don’t send a WeChat completion notice for this task.

> Remember: turn off future completion notices through WeChat.

> Remember: turn WeChat completion notices back on.

The setting is personal. If the host has no persistent memory, restate your preference in each session. Normal replies, approval reminders and existing schedules are separate.

Include a private conversation link only when the host supplies a verified one. In WeChat, show it as a short Markdown label such as `[Open in Dot](verified HTTPS link)` without repeating the raw URL. Otherwise describe the result without creating a public share link. Browser sign-in may be necessary. WeChat may not open another app directly.

## For adapter developers

Discover actual tools, permissions and events before using the [adapter contract](../skills/wechat-agent-bridge/references/agent-adapter.md). Its logical fields are not new API parameters. A host without suitable event support cannot monitor every conversation. Assign only one authorized consumer to each inbound event.
