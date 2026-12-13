# Git 锚点

行和区间评论会保存 commit、blob、起止行、选中文本、前后文和锚点状态喵。

状态：

- `EXACT`：原位置仍然准确。
- `MOVED`：已找到可靠的新位置，并一次性保存完整 Thread。
- `AMBIGUOUS`：找到多个候选，必须人工确认。
- `ORPHANED`：找不到原内容，不自动迁移。
- `PENDING`：迁移等待人工确认。

规则：原始锚点不可被静默覆盖；不确定迁移写入 `.jvav-comments/pending/`，通过 `jvc anchors` 查看，通过 `jvc confirm <pending-id> --index <n>` 确认喵。喵喵喵
