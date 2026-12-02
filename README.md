# sydocs

Sytronic Hub 文档站源码（Docusaurus 3），通过 **GitHub Pages** 发布到
<https://docs.sytronichub.com/>。

## 内容

- `docs/api/`：面向开发者的 API 开发文档
- `docs/help/`：帮助中心（侧边栏按分类自动生成）
- `i18n/`：多语言文案（zh-Hant / en / ja / ko / fr / de）
- `scripts/`：导出、繁转与机器翻译辅助脚本
- `static/`：品牌图与静态资源

文档正文由主仓库 `sytronichub` 的 `python manage.py export_docs` 导出后同步到这里。

## 本地预览

```bash
npm ci
npm run start
```

## 构建

```bash
npm ci
npm run build
```

默认 `baseUrl` 为 `/`，站点为 `https://docs.sytronichub.com`（自定义域名根路径）。

如果以后改回项目页 `sytronichub.github.io/sydocs/`：

```bash
DOCS_BASE_URL=/sydocs/ DOCS_SITE_ORIGIN=https://sytronichub.github.io npm run build
```

## 发布

- `main`：源码
- `gh-pages`：构建产物（GitHub Pages 的发布分支，仓库 Settings → Pages 指向该分支）
- `gh-pages` 根目录保留 `CNAME`（`docs.sytronichub.com`）与 `.nojekyll`

更新文档后的发布步骤：

```bash
npm ci
npm run build
# 把 build/ 的内容同步到 gh-pages 分支（保留 CNAME、.nojekyll）
git push origin main gh-pages
```

> 初始化仓库时使用的 token 没有 `workflow` scope，所以暂未加入
> `.github/workflows/pages.yml`。以后换上带该权限的 token，可把 Pages 的
> Source 改成 “GitHub Actions”，实现 push `main` 自动构建发布。
