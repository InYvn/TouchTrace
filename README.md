# TouchTrace · 透写台

在平板上叠放底图或绘画辅助线。沿图找消点，画透视、轴测图和方格。跟随数位板精绘区。

![透写台界面](docs/preview.png)

## 在 Mac 上安装

1. 打开支持在线安装此插件的 [Mipad DP Touch](https://github.com/InYvn/mipad-dp-touch) 2.5.0 或更高版本。
2. 进入「扩展」→「全部」，找到「透写台」，点「安装」。核对来源为 `InYvn/TouchTrace`，确认「下载并安装」。
3. 点「打开」。以后从同一张卡片点「更新」，也能从菜单栏的「插件」打开或收起。

插件在宿主内运行，独立发布版本。安装和更新由宿主完成，无需手动下载文件或更换平板模块。

## 试一试

用内置灯塔线稿试排版，在平板上放置底图并调整透明度。使用数位板模式时，底图跟随书写区。

显示底图需要识别到独立的平板屏幕。平板作主屏时请只连接另一块扩展屏。

## 数据与权限

只读取你选的 PNG、JPEG 或内置线稿。手动显示在平板上，底图不接收操作。不会截屏或保存副本，屏幕共享时可能看见底图。

## 开发与发布

使用 Python 3.10 或更高版本。构建和基础测试只依赖标准库，运行界面需要宿主提供的 macOS 环境和插件 API。

```sh
python3 -m unittest discover -s tests
python3 tools/make_plugin_zip.py
```

本仓库已包含所需模块和资源。更改版本时，同步修改 [plugin.json](plugin/plugin.json) 和 [入口模块](plugin/touchtrace_plugin/__init__.py) 中的 `VERSION`，更新[版本记录](CHANGELOG.md)，再运行上述命令。

为对应提交创建 `vX.Y.Z` 的正式 GitHub Release，上传 `dist/touchtrace-plugin-X.Y.Z.zip`，将构建命令输出的文件名及 SHA-256 整行写入发布说明。宿主按仓库、版本、文件名和摘要核对安装包。

代码最初来自 [Mipad DP Touch](https://github.com/InYvn/mipad-dp-touch/tree/8424a6f7c47de86c1cc4d7847a5414c9ad98bd0c/plugins/touchtrace)，按 [MIT 许可证](LICENSE) 开源。
