# -*- coding: utf-8 -*-
"""简体 → 繁體（台灣用語）批量生成 zh-Hant 文档。

用 OpenCC 的 ``s2twp``（含台湾用语替换：视频→影片、信息→資訊、登录→登入…），
只转换中文，代码块、URL、英文与错误码不受影响。

用法：python docs-site/scripts/make_zh_hant.py
已存在的手写译文（index.md、help/index.md、api/overview.md）不会被覆盖。
"""
from pathlib import Path

from opencc import OpenCC

REPO = Path(__file__).resolve().parents[2]
SRC = REPO / 'docs-site/docs'
DST = REPO / 'docs-site/i18n/zh-Hant/docusaurus-plugin-content-docs/current'

# 手写过的文件保持原样（质量高于机器转换）
KEEP = {'index.md', 'help/index.md', 'api/overview.md'}

cc = OpenCC('s2twp')

# s2twp 的少数短语不适合本产品，做人工纠正
OVERRIDES = {
    '釋出': '發佈',
    '許可權': '權限',
    '賬號': '帳號',
    '賬戶': '帳戶',
}


def convert(text: str) -> str:
    out = cc.convert(text)
    for bad, good in OVERRIDES.items():
        out = out.replace(bad, good)
    return out


def main() -> None:
    written = 0
    skipped = 0
    for src in sorted(SRC.rglob('*.md')):
        rel = src.relative_to(SRC)
        if rel.as_posix() in KEEP:
            skipped += 1
            continue
        dst = DST / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        text = src.read_text(encoding='utf-8')
        dst.write_text(convert(text), encoding='utf-8', newline='\n')
        written += 1
    print(f'written={written} kept={skipped}')


if __name__ == '__main__':
    main()
