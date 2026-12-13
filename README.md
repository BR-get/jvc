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

## 运行本地 WebUI

```powershell
python D:\Doc\jvav\src\jvav.py -f src\jvc_web.jvav -- --host 127.0.0.1 --port 0
```

命令会打印 `http://127.0.0.1:<port>/`，在浏览器打开即可浏览、搜索、新增、编辑、软删除评论，并查看待确认锚点喵。

## 中文文档

- [安装指南](docs/INSTALLATION.html)
- [架构说明](docs/ARCHITECTURE.html)
- [存储格式](docs/STORAGE_FORMAT.html)
- [CLI 参考](docs/CLI_REFERENCE.html)
- [Agent API 参考](docs/API_REFERENCE.html)
- [Agent 集成](docs/AGENT_INTEGRATION.html)
- [Git 锚点](docs/GIT_ANCHORS.html)
- [身份](docs/IDENTITY.html)
- [安全边界](docs/SECURITY.html)
- [故障排查](docs/TROUBLESHOOTING.html)
- [设计规范](docs/DESIGN_SYSTEM.html)

站点：`https://jvc.jvav-with-u.top`

## 当前状态

Phase 0–5 核心功能已完成：JSON 权威数据、可重建 SQLite 索引、数据一致性检查、Thread / Comment 生命周期、Git 锚点迁移与人工确认、CLI、Agent API 和中文文档喵。

## 许可证

Apache-2.0。详见 `LICENSE` 喵。喵喵喵
