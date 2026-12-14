# 安装指南

`jvc` 需要 JVAV 27.9 运行时和 Git。

## 从源码安装

```powershell
git clone https://github.com/BR-get/jvav.git
git clone https://github.com/BR-get/jvc.git
cd jvc
```

Windows：

```powershell
.\bin\jvc.cmd init
.\bin\jvc.cmd list
```

POSIX：

```sh
./bin/jvc init
./bin/jvc list
```

默认启动器会寻找相邻的 `jvav` 仓库。也可以设置 `JVAV_PY` 指向 `jvav.py`，或把 `jvav` 命令加入 PATH。

## 验证安装

```powershell
jvav info
jvavpkg --help
enevj --version
jvc status
```

四条命令都应成功喵。喵喵喵
