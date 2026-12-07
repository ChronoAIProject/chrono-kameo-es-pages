# chrono-kameo-es · Developer center / 开发者中心

Run the v0.4.3 LTS order example, then follow the guides for storage, writer handoff and read-model rebuilds. The two-node cluster walkthrough uses a pinned commit from the library’s main branch. [Cluster walkthrough](pages/developer/guide/en/cluster/index.html)

运行 v0.4.3 长期维护版的 Rust 订单示例，再查阅存储、写者交接和读模型重建指南。双节点集群演练使用库主分支上的固定提交。[集群演练](pages/developer/guide/zh/cluster/index.html)

[Official site / 官网](https://chronoaiproject.github.io/chrono-kameo-es-pages/) · [English](https://chronoaiproject.github.io/chrono-kameo-es-pages/guide/en/) · [中文](https://chronoaiproject.github.io/chrono-kameo-es-pages/guide/zh/) · [Roadmap / 路线图](https://github.com/ChronoAIProject/chrono-kameo-es-pages/issues/7) · [Library release / 库发行版](https://github.com/ChronoAIProject/chrono-kameo-es/releases/tag/v0.4.3)

## Local preview / 本地预览

From the repository root, build the site, start the preview server and open the address it prints.

在仓库根目录构建站点并启动预览服务，然后打开终端显示的地址。

```sh
./tbook build site
./tbook serve
```

Update both languages together and preserve their shared section anchors. Use the registered verification workflow before opening a PR. GitHub Pages deploys from `main`. [English source](pages/developer/guide/en/index.html) · [中文源文件](pages/developer/guide/zh/index.html) · [Verification / 验证](.chrono-harness/USAGE.md)
