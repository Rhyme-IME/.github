<p align="center"><img src="https://raw.githubusercontent.com/Rhyme-IME/.github/main/logo/logo.png" width="128" alt="韵"></p>

<h1 align="center">韵 Rhyme</h1>

<p align="center">使用 Rime 引擎和万象拼音的输入法，个人词库通过自己的 WebDAV 服务器在各设备间同步。</p>

| 项目 | 说明 | 安装 |
| --- | --- | --- |
| [macOS](https://github.com/Rhyme-IME/rhyme-mac) | 候选窗复刻系统拼音，带图形设置界面 | 自行编译，需要 macOS 26 和 Apple 芯片 |
| [Windows](https://github.com/Rhyme-IME/rhyme-windows) | 小狼毫分支，候选窗复刻微软拼音，带图形设置界面 | 自行编译，需要 Windows 11 x64 |
| [iOS](https://github.com/Rhyme-IME/rhyme-ios) | 26 键和 9 键拼音键盘 | 从 Actions 下载 IPA 后自行签名，需要 iOS 26 |
| [WebDAV](https://github.com/Rhyme-IME/rhyme-webdav) | 同步服务端，带查看同步情况和管理备份的网页 | Docker 镜像，可部署到 Unraid |
| [智能英文](https://github.com/Rhyme-IME/rhyme-smart-english) | 万象拼音插件，输入完整的英文单词时放在首选 | 三端内置，也可单独用于其他 Rime 输入法 |

macOS、Windows 和 iOS 端都自带同步，连接同一个服务器后共用：

- **词库**：自造词和词频，由 librime 合并，不会互相覆盖。
- **万象设置**：模糊音、简繁、英文候选等选项，默认关闭，可以选择同步哪些。
- **剪贴板**：最新复制的一条文字，默认关闭。

自有代码采用 GPL-3.0 协议。[rhyme-weasel](https://github.com/Rhyme-IME/rhyme-weasel) 是 Windows 端使用的小狼毫分支，改动在 `product` 分支。
