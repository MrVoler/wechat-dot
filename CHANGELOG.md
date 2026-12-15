# 版本记录 · Release notes

## 未发布 · Unreleased

- 区分桥接排队、iLink 接口受理与手机端确认。仅含有效服务端消息 ID 的回执可证明接口受理；HTTP 成功或未知回执不能证明送达，也不应触发盲目重发。
- 补充同优先级通知的公平领取和旧记录防重：避免到期旧租约反复占据队首，不清空历史，也不改变未到期的定时安排。
- 明确跨 Agent 仅按授权分派和取回结果；不假设普通会话会自动派发或主动回写。

The source now documents iLink acceptance versus handset delivery, safe handling of ambiguous sends, fair claiming without replaying old notices, and explicit cross-agent handoffs. The changes are source-only; existing release ZIPs are unchanged.

## 1.0.4 (source update)

- 微信通知与回复的链接使用简短 Markdown 标题，不重复附上长网址。
- Use short Markdown links in WeChat notices and replies; do not repeat the raw URL.

## 1.0.3

- 在 `agents/openai.yaml` 配置「微信 Dot」头像，供支持该界面的客户端显示。图标随包提供，仅用于项目展示，不适用 MIT 许可。
- 规则、适配契约和许可证与 1.0.2 逐字节一致。此版本不添加工具、权限或连接。

Compatible clients can now display the WeChat Dot icon using local SVG and PNG assets. The icons are for project display only and are not licensed under MIT. The rules, adapter contract and license are unchanged from 1.0.2. No tools, permissions or connections were added.

**Download:** `wechat-agent-bridge-1.0.3.zip` · 138,784 bytes

**SHA-256:** `6f0c96dc2ee1f2753009e308a329da2956dae708debb1e3945e23b5f0f85f780`

## 1.0.2

- 为已获授权的用户定义完成通知，默认开启，允许单次覆盖或按宿主支持保存个人偏好。
- 只在交付完成后发一次，能核实原会话链接时才附上；无链接或持久去重能力时明确限制。
- 保留原消息回复、审批提醒、即时与定时队列隔离和跨 Agent 适配约定。

This portable Skill defines opt-out completion notices for authorized users, handles private conversation links conservatively, and preserves the original reply, approval and scheduling rules. It does not add new server capabilities.

**Download:** `wechat-agent-bridge-1.0.2.zip` · 16,436 bytes

**SHA-256:** `20633c85aaf31f062c49506c3bb0a8ad99cada0b69d73bab3b599b71b4470e74`

The Skill content is in Chinese. See the [English guide](docs/usage.en.md) or [中文说明](docs/usage.md).

完整公开范围：Skill、适配契约、文档、打包脚本及许可证。随 1.0.3 ZIP 提供的两份图标仅限项目展示，不适用 MIT 许可。插件连接与私有服务未公开。
