# 更新日志

所有版本更新遵循 [语义化版本控制](https://semver.org/lang/zh-CN/) 规范。同一版本内多次修改更新既有条目为最终形态，不追加过程记录。

## [1.4.2] - 2026-12-14

- 修复 release `deleted` 事件被按发布通告展示：删除属管理动作，不再生成发布卡片/文本（#2）。

## [1.4.1] - 2026-12-12

- 声明类属性 `min_sdk_version = "2.10.0"`：ErisPulse 低于该版本时加载期报错并跳过本模块。
- 审计确认所用 SDK API（wait_reply、register_http_route、transcript.recent 防御式调用、list_sends hasattr 兜底）均不高于 2.10.0 基线，地板定稿 2.10.0。
