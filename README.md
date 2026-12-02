# chrono-kameo-es developer guide · 开发者指南

[English guide](https://chronoaiproject.github.io/chrono-kameo-es-pages/guide/en/) · [中文指南](https://chronoaiproject.github.io/chrono-kameo-es-pages/guide/zh/) · [Roadmap / 路线图](https://github.com/ChronoAIProject/chrono-kameo-es-pages/milestones)

Run the Rust order example, compare write acknowledgements and recoverability, and build a MongoDB query projection. Both editions use the same library tag. [chrono-kameo-es v0.3.0](https://github.com/ChronoAIProject/chrono-kameo-es/tree/v0.3.0)

本仓维护 Rust 开发者的中英文接入指南。两版使用同一订单示例讲解写入确认、重启恢复和查询投影。站点事项在本仓跟踪，库的 API 与实现由上游仓库维护。

## Local preview · 本地预览

From the repository root, run the following commands and open the address printed by the server.

在仓库根目录运行以下命令，然后打开终端显示的本地地址。

```sh
./tbook build site
./tbook serve
```

The site publishes both editions by default. Place matching changes in both guides and preserve their shared section anchors. [English source](pages/developer/guide/en/index.html) · [中文源文件](pages/developer/guide/zh/index.html) · [Site configuration](site.toml)

中英文页面默认同时发布。根地址根据语言偏好选择版本，也提供静态语言链接。修改两版内容时保持章节锚点一致，按改动范围运行 `./tbook test --list`、`./tbook test` 并构建站点。PR 合入 `main` 后由 Pages 工作流部署。 [贡献约定](CONTRIBUTING.md)
