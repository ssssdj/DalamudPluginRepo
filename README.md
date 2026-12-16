# DalamudPluginRepo

ssssdj 的 FF14 Dalamud 第三方插件仓库。**仓库地址只需添加一次**，以后可在游戏内安装和更新这里的插件。

## 插件列表

| 插件 | 用途 | 运行环境 | 使用说明 | 下载 |
| --- | --- | --- | --- | --- |
| [WeType IME Compat](https://github.com/ssssdj/WeTypeImeCompat) | 减少长按移动键后聊天框中的微信输入法残留拼音 | Windows x64、Dalamud API 15 | [首次使用与设置](https://github.com/ssssdj/WeTypeImeCompat#首次使用) | [最新版](https://github.com/ssssdj/WeTypeImeCompat/releases/latest) · [v0.5.5.0 ZIP](https://github.com/ssssdj/WeTypeImeCompat/releases/download/v0.5.5.0/WeTypeImeCompat-v0.5.5.0.zip) |

## 在线安装（推荐）

1. 在游戏聊天框输入 `/xlsettings`，打开「插件 → 自定义插件仓库」。
2. 粘贴以下地址，点击「＋」，确认已勾选并保存。

   ```text
   https://raw.githubusercontent.com/ssssdj/DalamudPluginRepo/main/repo.json
   ```

3. 输入 `/xlplugins`，刷新列表，搜索插件名称，安装并启用。

如果搜不到插件，请检查仓库地址是否完整、仓库是否已启用，以及当前 Dalamud API 版本是否符合插件要求。

## 本地安装

在插件列表中点击「最新版」，从发布页的 **Assets** 下载 ZIP 安装包。解压后按插件的[本地安装说明](https://github.com/ssssdj/WeTypeImeCompat#本地安装)添加 DLL 路径。同一插件只需选择一种安装方式。

## 更新与卸载

- **在线安装**：输入 `/xlplugins` 检查更新。卸载时先停用插件，再选择卸载。移除仓库地址不会卸载已安装的插件。
- **本地安装**：先停用插件，再用新版安装包替换原目录中的文件并重新启用。卸载时，在 `/xlsettings` 的「本地插件」中移除对应的 DLL 路径。

## 反馈与维护

- 仓库地址、插件列表或下载链接有问题，请提交到[仓库 Issues](https://github.com/ssssdj/DalamudPluginRepo/issues)。
- 微信输入法兼容问题，请提交到 [WeType IME Compat Issues](https://github.com/ssssdj/WeTypeImeCompat/issues)。
- 添加新插件请按[维护说明](DEVELOPING.md)提交 PR。也可查看[插件索引](repo.json)和[更新记录](CHANGELOG.md)。
