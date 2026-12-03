# chrono-kameo-es · Developer center / 开发者中心

Run the Rust order example, choose a storage and acknowledgement policy, and follow the production guides for writer handoff and read-model rebuilds. The site documents the 0.4.x LTS line at v0.4.3.

运行 Rust 订单示例，选择存储和确认策略，并按生产指南演练写者交接和读模型重建。本站以 v0.4.3 为基线，介绍 0.4.x 长期维护版。

[Official site / 官网](https://chronoaiproject.github.io/chrono-kameo-es-pages/) · [English](https://chronoaiproject.github.io/chrono-kameo-es-pages/guide/en/) · [中文](https://chronoaiproject.github.io/chrono-kameo-es-pages/guide/zh/) · [Roadmap / 路线图](https://github.com/ChronoAIProject/chrono-kameo-es-pages/issues/7) · [Library release / 库发行版](https://github.com/ChronoAIProject/chrono-kameo-es/releases/tag/v0.4.3)

## Local preview / 本地预览

From the repository root, build the site, start the preview server and open the address it prints.

在仓库根目录构建站点并启动预览服务，然后打开终端显示的地址。

```sh
./tbook build site
./tbook serve
```

Update both languages together and preserve their shared section anchors. Use the registered verification workflow before opening a PR. GitHub Pages deploys from `main`. [English source](pages/developer/guide/en/index.html) · [中文源文件](pages/developer/guide/zh/index.html) · [Verification / 验证](.chrono-harness/USAGE.md)
