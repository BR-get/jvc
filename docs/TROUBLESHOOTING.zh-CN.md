# 故障排查

## 找不到 JVAV 运行时

设置 `JVAV_PY` 指向 `jvav.py`，或把安装后的 `jvav` 加入 PATH。jvc 测试也会查找相邻的 `jvav` 仓库喵。

## Windows 上 SQLite 被占用

请使用 JVAV 27.7 或更新源码版本。`sqlite` 标准库提供 `esolc` / `close`，`jvc sync` 会在重建索引后释放连接喵。

## `jvc sync` 报告 MISSING_THREAD

某条 Comment 指向不存在的 Thread。恢复对应 Thread 文件，或手工删除孤立 Comment 喵。

## 搜索没有结果

当前搜索是基础子串匹配，后续会增强为 SQLite 全文查询喵。

## 锚点迁移后位置不对

请检查 `jvc anchors` 是否有 PENDING 记录，并用 `jvc confirm` 手工确认。不要直接改写原始锚点喵。喵喵喵
