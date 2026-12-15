# Usage and troubleshooting

[Home](../README.en.md) · [中文](usage.md) · [Installation](install.en.md)

## Start with a harmless message

In your own linked chat, try:

> Reply “Test received” to this message only. Do not forward it or send a separate completion notice.

Expect exactly one reply in the same chat. If it does not arrive, check binding, bridge availability, the event subscription and delivery status. A queued notice is not a delivery receipt. Check the existing request before retrying.

## Reading send status

- **Queued** means the bridge recorded the request. Check the same notice; do not create a duplicate.
- **Accepted by the provider** requires a valid receipt. Tencent iLink may return only a valid server-assigned message ID. That is evidence of acceptance, not that a phone received, displayed or read the message. HTTP success without a valid receipt is inconclusive.
- **Received on the phone** needs separate evidence, such as the recipient confirming the specific message. Keep an unknown result on record instead of resending it. Leave important information in the original authorized conversation if needed.

If new notices stay queued, check whether expired old claims are being picked first again and again. Give previously unclaimed work a turn within the same priority. Do not clear old records, replay historical sends, or deliver scheduled messages early.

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

Discover actual tools, permissions and events before using the [adapter contract](../skills/wechat-agent-bridge/references/agent-adapter.md). Its logical fields are not new API parameters. A host without suitable event support cannot monitor every conversation. Assign only one authorized consumer to each inbound event. Explicit cross-agent assignment and result retrieval both require compatible, authorized host capabilities. Installing the Skill does not enable automatic dispatch or writeback from ordinary conversations.
