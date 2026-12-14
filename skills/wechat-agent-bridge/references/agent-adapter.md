# 跨 Agent 适配契约 v1

此文档是可移植规范，不代表下列通用字段已经在现有服务端实现。既有 Dot/Codex 工具接口保持原样。

## 逻辑层与能力映射

Agent 宿主 → 宿主审批/事件适配器 → 已授权的微信桥接 → 本人私聊。

| 逻辑能力 | 现有桥接工具 | 约束 |
|---|---|---|
| 即时主动通知 | notify_wechat_owner | 默认 immediate；仅绑定本人 |
| 正式审批提醒 | notify_wechat_owner | Dot/Codex 使用 authorization + 对应 approval_target；其他宿主用 status + 真实宿主名称作为兼容降级 |
| 任务完成提醒 | notify_wechat_owner | 默认开启；status + immediate；个人记忆可覆盖；正文附真实私有会话链接 |
| 送达查询 | wechat_notice_status | 查询真实 notice ID，区分已受理和已送达 |
| 修改优先级 / 撤销 | set_wechat_notice_priority / cancel_wechat_notice | 仅本人排队通知；不修改定时任务 |
| 消息事件 | wechat.message.created | 按宿主能力注册，防止重复消费 |
| 私聊文本/附件 | send_wechat_reply / send_wechat_reply_part / 附件相关工具 | 原事件 message_id，不自定义收件人 |
| 健康检查 | wechat_bridge_status | 订阅状态并不等于全部功能健康 |

未来适配器可内部使用如下统一通知结构，再映射到经过发现的真实工具。以下是逻辑模型，**不是可直接提交给现有 MCP 工具的参数**。

```json
{
  "schema_version": "1",
  "agent_id": "example-agent",
  "kind": "authorization",
  "priority": "immediate",
  "request_id": "host-generated-opaque-id",
  "task_summary": "任务摘要",
  "requested_action": "待审批操作",
  "reason": "申请原因",
  "user_action": "前往原宿主正式审批"
}
```

- agent_id 与 request_id 由真实宿主产生；审批链接仅在可信且不携带凭据时可附加。内部去重建议按 agent_id + request_id；已有桥接不承诺该级别的服务端幂等性。
- Agent 必须在正式审批请求产生时触发通知；若需要跨宿主自动化，应通过宿主官方支持的审批事件、hook 或授权前的通知流程接入。若宿主未提供此能力，不宣称自动拦截所有审批。
- 建议返回 accepted/queued/sent/failed/unknown 等状态，实际桥接状态字段以工具响应为准；超时先查询再决定是否有限重试。
- 不将聊天回复或通知结果作为宿主审批凭证；跨 Agent 不共享登录凭据、审批权限、事件 ID 或未授权数据。
- 只有确认可用的远程 MCP 端点、认证及宿主接入机制后才配置外部 Agent；本规范不猜测端点、不公开现有私有 App，不新增权限。

## 任务完成通知适配

逻辑默认值：`task_completion_notifications.enabled = true`。仅对已授权绑定用户生效；用户当前指令及最新长期记忆可以覆盖默认值，关闭仅影响完成通知。用户隔离由真实绑定身份和宿主提供的用户设置实现，不把插件作者的偏好用于其他人。

建议逻辑事件 `task.completed`（非现有 MCP event 名称），包括真实 `agent_id`、`conversation_id`、`completion_id`、`task_summary`、可选 `conversation_url`。仅在宿主实际提供这些字段时使用。真实工具调用兼容示例：`notify_wechat_owner({kind: "status", priority: "immediate", text: "任务已完成\n会话：…\n结果：…\n查看：…"})`。不得将逻辑字段直接传入现有工具。

宿主有官方完成 hook 时优先接入；否则在最终交付阶段由 Skill 主动调用。未加载插件、未绑定、无工具权限的会话不可保证自动发送。真实链接缺失时注明缺失，不生成公开分享或猜测链接。手机 App 唤起依赖客户端支持，保留 HTTPS 浏览器访问路径。建议持久去重键为绑定用户 + agent_id + conversation_id + completion_id；现有工具无该字段，需宿主/适配器支持才可实现跨进程幂等。

## 回归验收清单

1. 原 Dot 绑定、订阅、应用 ID、现有工具签名和任务调度保持不变。
2. 两条未来定时通知在队列中时，即时通知先送达；原定时通知不提前、不取消。
3. 审批通知显示实际 Agent、操作和审批步骤；审批前任务不得执行。
4. 通知受理后能查询实际状态；失败或未知状态不误报已送达。
5. 原路短文本、长文分段、附件收发不串话，不重复回复。
6. 其他宿主接入以显式授权、兼容性检查和独立测试为前提，未通过测试不启用生产路由。
7. 现有通知优先级调整、撤销、晨报、手动收件箱以及静默时段规则不回归。
8. 新绑定且无覆盖偏好的用户默认收到任务完成通知；用户记忆关闭后不发完成通知，重新开启后恢复；用户之间互不影响，审批和原路回复不受影响。
9. 两个会话各完成一轮反馈，各发一次；同一完成事件重放不重复发送（需具备持久去重的适配器）；阶段性进度不误报完成。
10. 使用实际会话私有链接，在已登录手机端验证打开对应会话；无法获得链接时仍提供诚实的完成提醒，不发公开分享链接或虚构 ID。App 唤起需在真实微信及手机端单独验证。
11. 无插件加载、权限不足、无绑定或无完成 hook 时，按实际能力降级，不能宣称全局事件监听已经实现。
