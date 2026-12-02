# sydocs

Sytronic Hub 文档站源码（Docusaurus），通过 **GitHub Pages** 发布。

- 站点：https://sytronichub.github.io/sydocs/
- 内容：`docs/`（API 文档 + 帮助中心）
- 本地预览：`npm ci && npm run start`
- 构建：`npm ci && DOCS_BASE_URL=/sydocs/ DOCS_SITE_ORIGIN=https://sytronichub.github.io npm run build`

## 发布方式

当前 Pages 使用 **`gh-pages` 分支**（仓库 Settings → Pages），`main` 只放源码。
修改文档后：

```bash
npm ci
DOCS_BASE_URL=/sydocs/ DOCS_SITE_ORIGIN=https://sytronichub.github.io npm run build
touch build/.nojekyll
# 把 build/ 内容更新到 gh-pages 分支后 push
```

> 本仓库初始化时使用的 GitHub token 没有 `workflow` scope，所以暂未加入
> `.github/workflows/pages.yml`。如果以后补上 workflow，可把 Pages 的
> Source 改成 “GitHub Actions”，实现 push `main` 自动发布。

## 注意

- `baseUrl` 与构建命令里的 `DOCS_BASE_URL` 必须一致（当前 `/sydocs/`）。
- 如果以后绑定 `docs.sytronichub.com` 自定义域名，需要把 `baseUrl` 改回 `/`，
  并在仓库 Pages 设置里填写 Custom domain。
- 文档正文由主仓库的 `python manage.py export_docs` 导出后同步到这里。
