# JVAV Comments (jvc)

本地优先、仓库级的 JVAV 结构化评论系统喵。

权威数据保存在 `.jvav-comments/` 的 UTF-8 JSON 文件中；SQLite 索引可以重建且不纳入 Git。项目主要使用 JVAV 27.7 标准库实现，Python 仅用于启动和测试胶水喵。

## 快速开始

```powershell
git clone https://github.com/BR-get/jvav.git
git clone https://github.com/BR-get/jvc.git
cd jvc
.\bin\jvc.cmd init
.\bin\jvc.cmd add --file README.md --message "这里需要补充说明" --author tester
.\bin\jvc.cmd list
```

## 中文文档

- [安装指南](docs/INSTALLATION.zh-CN.md)
- [架构说明](docs/ARCHITECTURE.zh-CN.md)
- [存储格式](docs/STORAGE_FORMAT.zh-CN.md)
- [CLI 参考](docs/CLI_REFERENCE.zh-CN.md)
- [Agent API 参考](docs/API_REFERENCE.zh-CN.md)
- [Agent 集成](docs/AGENT_INTEGRATION.zh-CN.md)
- [Git 锚点](docs/GIT_ANCHORS.zh-CN.md)
- [身份](docs/IDENTITY.zh-CN.md)
- [安全边界](docs/SECURITY.zh-CN.md)
- [故障排查](docs/TROUBLESHOOTING.zh-CN.md)

站点：`https://jvc.jvav-with-u.top`

## 当前状态

Phase 0–5 核心功能已完成：JSON 权威数据、可重建 SQLite 索引、数据一致性检查、Thread / Comment 生命周期、Git 锚点迁移与人工确认、CLI、Agent API 和中文文档喵。

## 许可证

Apache-2.0。详见 `LICENSE` 喵。喵喵喵
