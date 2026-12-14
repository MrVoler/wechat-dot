# 可复现发布 · Reproducible releases

[中文首页](../README.md) · [English](../README.en.md)

## 本地打包 · Build locally

使用 Python 3.9 或更新版，无第三方依赖。在仓库根目录执行：

Run with Python 3.9+ from the repository root. No third-party dependencies or network access are required.

```sh
python3 tools/package.py
python3 tools/package.py --check dist/wechat-agent-bridge-1.0.3.zip
(cd dist && shasum -a 256 -c wechat-agent-bridge-1.0.3.zip.sha256)
```

输出只有 ZIP 和 SHA-256 校验文件。ZIP 使用固定时间戳、固定权限与排序，不携带系统元数据。目录中有多余文件、符号链接、内容摘要不一致或同名不同内容时，构建拒绝继续。

The build produces a ZIP and a checksum. Entries have fixed timestamps, modes and ordering. The script rejects extra files, symlinks, unexpected changes or a conflicting output file.

## 发布顺序 · Release checklist

1. 核对经授权的 Skill 与引用文档原文。更新 `VERSION`、固定摘要、安装说明和 [CHANGELOG](../CHANGELOG.md)。仅在审核修改后更新摘要。
2. 在干净的独立副本执行上面的构建，解压比对六份文件；复查提交内容、历史、作者和许可。不要从私有桥接仓库复制 Git 历史。
3. 只为已确认的提交创建 `v<版本>` 标签。在 [GitHub Releases](https://github.com/MrVoler/wechat-dot/releases) 发布同一版本，附上 ZIP 和校验文件。发布前不启动自动上传。
4. 用新的下载重新校验 SHA-256，并比对官网副本。已发布的文件不原位替换；更改内容请使用新版本。

Review every source change and update the version, pinned digests, docs and release notes. Rebuild in a clean directory, compare all six files, and verify the commit’s content, history, attribution and license. Tag only the approved commit. Publish the archive and its checksum as release assets, then verify both the release download and site copy. Never replace a published asset with different bytes.

The two bundled icons and the repository artwork are for project display only, outside the [MIT License](../LICENSE). No private app configuration, service source, credentials, chats or account data belong in a release.
