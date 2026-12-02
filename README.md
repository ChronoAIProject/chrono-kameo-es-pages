# chrono-kameo-es 开发者站点

[阅读在线指南](https://chronoaiproject.github.io/chrono-kameo-es-pages/) · [查看站点路线图](https://github.com/ChronoAIProject/chrono-kameo-es-pages/milestones)

本仓维护面向 Rust 开发者的中文接入指南。首版使用 [chrono-kameo-es v0.3.0](https://github.com/ChronoAIProject/chrono-kameo-es/tree/v0.3.0) 的订单示例，讲解写入确认、重启恢复与查询投影。站点建设事项在本仓跟踪，库的 API 与实现由上游仓库维护。

## 本地预览

在仓库根目录运行下面的命令，然后打开终端显示的本地地址。

```sh
./tbook build site
./tbook serve
```

[站点首页](pages/developer/index.html) 是项目自有页面。[站点配置](site.toml) 选择首页并隐藏模板示例书。[样式表](static/site-theme.css) 使用构建产物中的主题变量。修改前阅读[贡献约定](CONTRIBUTING.md)，按改动范围运行 `./tbook test --list`、`./tbook test` 并构建站点。PR 合入 `main` 后由 Pages 工作流部署。
