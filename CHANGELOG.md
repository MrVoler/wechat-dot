# 版本记录 · Release notes

## 1.0.2

- 为已获授权的用户定义完成通知，默认开启，允许单次覆盖或按宿主支持保存个人偏好。
- 只在交付完成后发一次，能核实原会话链接时才附上；无链接或持久去重能力时明确限制。
- 保留原消息回复、审批提醒、即时与定时队列隔离和跨 Agent 适配约定。

This portable Skill defines opt-out completion notices for authorized users, handles private conversation links conservatively, and preserves the original reply, approval and scheduling rules. It does not add new server capabilities.

**Download:** `wechat-agent-bridge-1.0.2.zip` · 16,436 bytes

**SHA-256:** `20633c85aaf31f062c49506c3bb0a8ad99cada0b69d73bab3b599b71b4470e74`

The Skill content is in Chinese. See the [English guide](docs/usage.en.md) or [中文说明](docs/usage.md).

完整公开范围：Skill、适配契约、文档、打包脚本及许可证。图标仅限本项目展示，不随 ZIP 分发。插件连接与私有服务未公开。
