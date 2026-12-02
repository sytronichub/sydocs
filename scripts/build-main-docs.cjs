/**
 * 构建「主站托管版」文档站：baseUrl 必须是 /docs/，否则站内链接（/api/overview、
 * /assets/…、/help…）都会跳到主站根路径上，导致 404。
 *
 * 产出目录 build-main/，随后把里面的内容覆盖到仓库根的 docs_build/。
 *
 * 用法：node scripts/build-main-docs.cjs
 */
const { spawnSync } = require('child_process');
const path = require('path');

const env = {
  ...process.env,
  DOCS_BASE_URL: '/docs/',
  DOCS_SITE_ORIGIN: 'https://www.sytronichub.com',
  DOCS_OUT_DIR: 'build-main',
};

const result = spawnSync(
  process.platform === 'win32' ? 'npx.cmd' : 'npx',
  ['docusaurus', 'build', '--out-dir', 'build-main', '--no-minify'],
  { cwd: path.join(__dirname, '..'), env, stdio: 'inherit' },
);

process.exit(result.status ?? 1);
