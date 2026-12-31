# 安装、校验与更新

## 导入 ZIP

下载 [aoying-capital-v1.7.5.zip](https://github.com/zz5475/aoying-capital-skill/releases/download/v1.7.5/aoying-capital-v1.7.5.zip)，在支持 Skill 的客户端上传。解压安装时保留 `aoying-capital/` 文件夹，确认里面有 `SKILL.md`。

GitHub 自动生成的 `Source code (zip)` 和 `Code → Download ZIP` 包含整个仓库，直接上传可能会报 `No valid SKILL.md found`。

## 校验安装包

将 [SHA256SUMS.txt](https://github.com/zz5475/aoying-capital-skill/releases/download/v1.7.5/SHA256SUMS.txt) 和 ZIP 放在同一目录，保留原文件名。在该目录运行对应命令，看到 `OK` 或 `True` 即通过。

| 系统 | 命令 |
| --- | --- |
| Linux | `sha256sum -c SHA256SUMS.txt` |
| macOS | `shasum -a 256 -c SHA256SUMS.txt` |
| Windows PowerShell | `(Get-FileHash .\aoying-capital-v1.7.5.zip -Algorithm SHA256).Hash -eq (Get-Content .\SHA256SUMS.txt).Split(' ')[0]` |

## 终端安装

已安装 Node.js 和 `npx` 时运行：

```bash
npx skills add zz5475/aoying-capital-skill --skill aoying-capital
```

更新或卸载：

```bash
npx skills update aoying-capital
npx skills remove aoying-capital
```

已有本地仓库时，也可以直接让助手读取 [SKILL.md](../skills/aoying-capital/SKILL.md)。

[返回 README](../README.md)
