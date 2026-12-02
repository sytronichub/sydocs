# sydocs

Sytronic Hub 文档站源码（Docusaurus），通过 **GitHub Pages** 发布。

- 站点：https://docs.sytronichub.com/
- 内容：`docs/`（API 文档 + 帮助中心）
- 本地预览：`npm ci && npm run start`
- 构建：`npm ci && npm run build`（自定义域名根路径 `/`）

## 发布方式

当前 Pages 使用 **`gh-pages` 分支**（仓库 Settings → Pages），`main` 只放源码。
修改文档后：

```bash
npm ci
npm run build
touch build/.nojekyll
# 把 build/ 内容更新到 gh-pages 分支后 push
```

> 本仓库初始化时使用的 GitHub token 没有 `workflow` scope，所以暂未加入
> `.github/workflows/pages.yml`。如果以后补上 workflow，可把 Pages 的
> Source 改成 “GitHub Actions”，实现 push `main` 自动发布。

## 注意

- `baseUrl` 当前是 `/`（自定义域名 `docs.sytronichub.com`）。
- 如果以后改回项目页 `sytronichub.github.io/sydocs/`，把 `baseUrl` 改成 `/sydocs/`
  并设置 `DOCS_BASE_URL=/sydocs/`。
- 文档正文由主仓库的 `python manage.py export_docs` 导出后同步到这里。
