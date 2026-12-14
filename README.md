# JVAV Comments (jvc)

本地优先、仓库级的 JVAV 结构化评论系统喵。

权威数据保存在 `.jvav-comments/` 的 UTF-8 JSON 文件中；SQLite 索引可以重建且不纳入 Git。项目主要使用 JVAV 27.9 标准库实现，Python 仅用于启动和测试胶水喵。

## 快速开始

Windows 一键安装：

```powershell
irm https://jvc.jvav-with-u.top/install.ps1 | iex
```

打开新终端，在任意 Git 仓库使用：

```powershell
jvc --help
cd <your-repository>
jvc init
jvc add --file README.md --message "这里需要补充说明" --author tester
jvc list
```

`jvc --help` 会列出所有命令；`jvc <command> --help` 查看单个命令用法。未知命令会返回非零退出码，不会静默修改数据喵。默认输出人读文本，Agent/脚本需要 JSON 时加 `--json` 喵。数据、索引或配置有问题时先跑 `jvc doctor` 喵。

## 运行本地 WebUI

```powershell
jvc web
```

WebUI 在当前终端前台运行并打印本机地址，按 `Ctrl+C` 退出，不会额外弹窗。页面现在是 CodeMirror 只读编辑器：左侧递归文件树可以原地展开多层目录，文件以标签页打开，支持行号、语法高亮、选区、面包屑和状态栏。支持 JVAV、JS/TS、Python、Java、C/C++、Go、Rust、JSON、HTML/CSS、Markdown、YAML、Shell、SQL 和 XML 高亮。点击任意代码行，评论输入框会直接出现在该行下方；停止输入 700ms 自动保存，不需要点提交。提交后 Thread 卡片也在行下方，可直接回复、resolve/reopen。右侧 Thread 列表只做导航，点击会跳到对应文件和行喵。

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

站点：`https://jvc.jvav-with-u.top`

## 当前状态

Phase 0–5 核心功能已完成：JSON 权威数据、可重建 SQLite 索引、数据一致性检查、Thread / Comment 生命周期、Git 锚点迁移与人工确认、CLI、Agent API 和中文文档喵。

## 许可证

Apache-2.0。详见 `LICENSE` 喵。喵喵喵
