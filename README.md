# Rhyme-IME/.github

组织主页和 logo 的原版。

- `profile/README.md`：显示在[组织主页](https://github.com/Rhyme-IME)。
- `logo/square.svg`：logo 原版，铺满方形，用于 iOS 图标和组织头像。`square.png` 是它的 1024 像素版本。
- `logo/logo.svg`、`logo.png`：圆角版，四周透明，用于文档和网页。
- `logo/logo.ico`：Windows 图标，包含 16 到 256 像素共 9 种尺寸，小尺寸的文字经过放大。

修改 `square.svg` 后运行 `logo/build.py` 重新生成其他文件，再更新到各个项目。macOS 的图标由 rhyme-mac 在构建时生成，不使用这里的文件。
