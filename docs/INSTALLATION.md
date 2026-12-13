# Installation

`jvc` requires a JVAV 27.7 runtime checkout and Git.

## From source

```powershell
git clone https://github.com/BR-get/jvav.git
git clone https://github.com/BR-get/jvc.git
cd jvc
```

Windows:

```powershell
.\bin\jvc.cmd init
.\bin\jvc.cmd list
```

POSIX:

```sh
./bin/jvc init
./bin/jvc list
```

The launcher expects the JVAV checkout at `../jvav` by default. Set `JVAV_PY` to override the runtime path.
