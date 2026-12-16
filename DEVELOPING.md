# 维护说明

在仓库根目录用 Python 3 执行 `python validate.py`。推送、PR 及手动运行 Validate index 时执行同一检查。校验结构和链接格式，不请求未发布文件。

加入插件前先发布可匿名下载的 ZIP，确认根目录含同名 DLL 和 Manifest。由 Manifest 复制 Author、Name、InternalName、AssemblyVersion、DalamudApiLevel、ApplicableVersion、Punchline、Description、RepoUrl。补充 DownloadLinkInstall、DownloadLinkUpdate 和 LastUpdate（正式发布时间的 Unix 秒数）。链接使用 HTTPS，下载路径以 .zip 结尾。版本为四段数字，API 为整数 15。

在最新 main 的数组中按 InternalName 更新或追加一项，保留其他插件及扩展字段。可选图标放在 icons 下。同步 README 列表，运行校验，提交 PR。自动发布使用 GitHub Contents API 的文件 SHA 防止并发覆盖，冲突时重新读取并合并。不要提交令牌。
