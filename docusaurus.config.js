// @ts-check
// Sytronic Hub 文档站配置：API 开发文档 + 帮助中心
//
// 内容来源：
//   docs/api/**   ← developer/templates/developer/api_docs.html（由 manage.py export_docs 转换）
//   docs/help/**  ← helpcenter 的 HelpCategory / HelpArticle（由 manage.py export_docs 导出）
//
// 改内容后：python manage.py export_docs → npm run build → 覆盖 ../docs_build
const fs = require('fs');
const path = require('path');
const { themes } = require('prism-react-renderer');

// 与主站页头完全一致的处理方式（见 sytronichubapp/templates/base.html）：
//   <a class="flex items-center gap-2"> + 32px 圆角 9px 的 PNG 图标 + .brand-header 下 18px 高的文字 SVG
const wordmarkInner = fs
  .readFileSync(path.join(__dirname, 'static/brand/wordmark-inner.svg'), 'utf8')
  .trim();

const brandLockup = [
  '<a class="brand-lockup" href="' + (process.env.DOCS_BASE_URL || '/') + '" aria-label="Sytronic Hub">',
  '<img class="brand-mark" src="' + (process.env.DOCS_BASE_URL || '/') + 'img/solar-logo.png" alt="Sytronic Hub Logo" />',
  '<span class="brand-wordmark" style="color: currentColor">',
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1797 288" role="img" aria-label="Sytronic Hub">',
  wordmarkInner,
  '</svg>',
  '</span>',
  '</a>',
].join('');

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Sytronic Hub 文档',
  tagline: 'API 开发文档与帮助中心',
  // 与主站同一份 favicon（static/images/favicon.ico）
  favicon: 'img/favicon.ico',

  // 两个部署目标共用一个配置：
  //   docs 子域：baseUrl '/'（默认）
  //   主站托管：baseUrl '/docs/'（用 scripts/build-main-docs.cjs 构建）
  url: process.env.DOCS_SITE_ORIGIN || 'https://docs.sytronichub.com',
  baseUrl: process.env.DOCS_BASE_URL || '/',

  organizationName: 'sytronichub',
  projectName: 'syhub',

  onBrokenLinks: 'warn',
  onBrokenMarkdownLinks: 'warn',

  markdown: {
    format: 'md',
  },

  i18n: {
    defaultLocale: 'zh-Hans',
    locales: ['zh-Hans', 'zh-Hant', 'en', 'ja', 'ko', 'fr', 'de'],
    localeConfigs: {
      'zh-Hans': { label: '简体中文', direction: 'ltr' },
      'zh-Hant': { label: '繁體中文', direction: 'ltr' },
      en: { label: 'English', direction: 'ltr' },
      ja: { label: '日本語', direction: 'ltr' },
      ko: { label: '한국어', direction: 'ltr' },
      fr: { label: 'Français', direction: 'ltr' },
      de: { label: 'Deutsch', direction: 'ltr' },
    },
  },

  themes: [
    [
      require.resolve('@easyops-cn/docusaurus-search-local'),
      {
        hashed: true,
        language: ['zh', 'en', 'ja'],
        docsRouteBasePath: '/',
        highlightSearchTermsOnTargetPage: true,
        explicitSearchResultPath: true,
      },
    ],
  ],

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          routeBasePath: '/',
          sidebarPath: require.resolve('./sidebars.js'),
        },
        blog: false,
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      colorMode: {
        defaultMode: 'light',
        respectPrefersColorScheme: true,
      },
      navbar: {
        // 不用 logo/title：品牌由下面的 html 项整条渲染，才能做到「图标 + 文字」与主站一致
        hideOnScroll: false,
        items: [
          { type: 'html', value: brandLockup, position: 'left' },
          { to: '/api/overview', label: 'API 开发文档', position: 'left' },
          { to: '/help', label: '帮助中心', position: 'left' },
          {
            type: 'localeDropdown',
            position: 'right',
          },
          {
            href: 'https://developer.sytronichub.com',
            label: '开发者控制台',
            position: 'right',
          },
          {
            href: 'https://www.sytronichub.com',
            label: '返回主站',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: '文档',
            items: [
              { label: 'API 开发文档', to: '/api/overview' },
              { label: '帮助中心', to: '/help' },
            ],
          },
          {
            title: '相关站点',
            items: [
              { label: '主站', href: 'https://www.sytronichub.com' },
              { label: '创作中心', href: 'https://creator.sytronichub.com' },
              { label: '账号中心', href: 'https://account.sytronichub.com' },
            ],
          },
        ],
        copyright: `© ${new Date().getFullYear()} Sytronic Hub`,
      },
      prism: {
        theme: themes.github,
        darkTheme: themes.dracula,
        additionalLanguages: ['bash', 'json', 'python', 'kotlin', 'swift'],
      },
    }),
};

module.exports = config;
