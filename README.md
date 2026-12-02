# sydocs

Sytronic Hub 文档站源码（Docusaurus），通过 GitHub Actions 部署到 GitHub Pages。

- 站点：https://sytronichub.github.io/sydocs/
- 内容来源：`docs/`（API 文档 + 帮助中心）
- 构建：`npm ci && npm run build`
- 本地预览：`npm run start`
- 推送到 `main` 后自动构建并发布 `build/` 到 Pages。

> 文档正文由主仓库的 `python manage.py export_docs` 导出后同步到这里；
> 修改 `docusaurus.config.js` 的 `baseUrl` 时，必须同步改 workflow 里的
> `DOCS_BASE_URL`，否则站内链接与静态资源会 404。
