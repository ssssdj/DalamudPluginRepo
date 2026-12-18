# DalamudPluginRepo

ssssdj 的 FF14 Dalamud 第三方插件仓库。**仓库地址只需添加一次**，以后可在游戏内安装和更新这里的插件。

## 插件列表

| 插件 | 用途 | 运行环境 | 使用说明 | 下载 |
| --- | --- | --- | --- | --- |
| [WeType IME Compat](https://github.com/ssssdj/WeTypeImeCompat) | 减少游戏中按过的字母被带入聊天框等输入框的情况 | Windows x64、Dalamud API 15 | [首次使用与设置](https://github.com/ssssdj/WeTypeImeCompat#首次使用) | [最新版](https://github.com/ssssdj/WeTypeImeCompat/releases/latest) · [v0.5.8.0 ZIP](https://github.com/ssssdj/WeTypeImeCompat/releases/download/v0.5.8.0/WeTypeImeCompat-v0.5.8.0.zip) |

WeType IME Compat 最初为微信输入法开发，也可能适用于其他有类似字母残留问题的输入法。默认仅对微信输入法生效。

## 在线安装（推荐）

1. 在游戏聊天框输入 `/xlsettings`，打开「插件 → 自定义插件仓库」。
2. 粘贴以下地址，点击「＋」，确认已勾选并保存。

   ```text
   https://raw.githubusercontent.com/ssssdj/DalamudPluginRepo/main/repo.json
   ```

3. 输入 `/xlplugins`，刷新列表，搜索插件名称，安装并启用。

如果搜不到插件，请检查仓库地址是否完整、仓库是否已启用，以及当前 Dalamud API 版本是否符合插件要求。

## 本地安装

同一插件只需选择一种安装方式。若已在线安装，请先停用在线版本。

1. 在本页[插件列表](#插件列表)中点击对应的 ZIP 链接下载安装包。
2. 将安装包完整解压到固定文件夹，保留原有目录结构。找到与插件 JSON 文件同名的主 DLL，复制它的完整路径。
3. 在游戏聊天框输入 `/xlsettings`，打开「插件 → 本地插件」，粘贴 DLL 的完整路径。路径应以 `.dll` 结尾。
4. 点击「＋」，确认该路径已勾选并保存。
5. 输入 `/xlplugins`，找到刚添加的插件并启用。

## 更新与卸载

- **在线安装**：输入 `/xlplugins` 检查更新。卸载时先停用插件，再选择卸载。移除仓库地址不会卸载已安装的插件。
- **本地安装**：先停用插件，再用新版安装包替换原目录中的文件并重新启用。卸载时，在 `/xlsettings` 的「本地插件」中移除对应的 DLL 路径。

## 反馈与维护

- 仓库地址、插件列表或下载链接有问题，请提交到[仓库 Issues](https://github.com/ssssdj/DalamudPluginRepo/issues)。
- 微信输入法兼容问题，请提交到 [WeType IME Compat Issues](https://github.com/ssssdj/WeTypeImeCompat/issues)。
- 添加新插件请按[维护说明](DEVELOPING.md)提交 PR。也可查看[插件索引](repo.json)和[更新记录](CHANGELOG.md)。
