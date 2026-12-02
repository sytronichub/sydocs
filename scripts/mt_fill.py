# -*- coding: utf-8 -*-
"""用 MyMemory 免费接口给文档做机器翻译初稿（本次先做 ko）。

策略：
* 只翻译**正文中文行**：front-matter 的 key、代码块、行内 code、URL、英文原样保留；
* ``Sytronic Hub`` 先用占位符保护，翻完还原；
* 结果写到 ``i18n/<locale>/...``，并在文件头加 ``mt: true`` 标记（便于后续人工校对）；
* 每请求间隔 1.2 秒，``quotaFinished`` 时停止并报告已完成数量。
"""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

SRC = Path('docs-site/docs')
CACHE = Path('.mt_cache.json')
UA = 'SytronicDocsMT/1.0'

PLACEHOLDER = '[[[SH]]]'


def load_cache() -> dict:
    if CACHE.exists():
        return json.loads(CACHE.read_text(encoding='utf-8'))
    return {}


def save_cache(cache: dict) -> None:
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding='utf-8', newline='\n')


def mt(text: str, target: str, cache: dict) -> str | None:
    """返回译文；配额用尽返回 None。"""
    key = f'{target}\u0000{text}'
    if key in cache:
        return cache[key]
    query = urllib.parse.quote(text)
    url = ('https://api.mymemory.translated.net/get?q=' + query
           + '&langpair=' + urllib.parse.quote('zh-CN|' + target))
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode('utf-8', 'replace'))
    except Exception:
        return None
    if data.get('quotaFinished'):
        return None
    translated = (data.get('responseData') or {}).get('translatedText') or ''
    if not translated:
        return None
    translated = translated.replace('&quot;', '"').replace('&#39;', "'")
    cache[key] = translated
    return translated


CJK = re.compile(r'[\u4e00-\u9fff]')
INLINE_CODE = re.compile(r'`[^`]*`')


def translate_block(text: str, target: str, cache: dict) -> str | None:
    """翻译一段中文文本；保留行内 code。"""
    parts = []
    last = 0
    for match in INLINE_CODE.finditer(text):
        parts.append(('text', text[last:match.start()]))
        parts.append(('code', match.group(0)))
        last = match.end()
    parts.append(('text', text[last:]))

    out = []
    for kind, chunk in parts:
        if kind == 'code' or not CJK.search(chunk):
            out.append(chunk)
            continue
        guarded = chunk.replace('Sytronic Hub', PLACEHOLDER)
        translated = mt(guarded, target, cache)
        if translated is None:
            return None
        out.append(translated.replace(PLACEHOLDER, 'Sytronic Hub'))
        time.sleep(1.1)
    return ''.join(out)


def translate_markdown(text: str, target: str, cache: dict) -> str | None:
    lines = text.splitlines()
    out = []
    in_code = False
    in_front = False
    for index, line in enumerate(lines):
        stripped = line.strip()
        if index == 0 and stripped == '---':
            in_front = True
            out.append(line)
            continue
        if in_front:
            out.append(line)
            if stripped == '---':
                in_front = False
            continue
        if stripped.startswith('```'):
            in_code = not in_code
            out.append(line)
            continue
        if in_code or not CJK.search(line):
            out.append(line)
            continue
        if stripped.startswith('#') or stripped.startswith('|') or stripped.startswith('-') or stripped.startswith('*'):
            prefix = line[:len(line) - len(line.lstrip())]
            marker = ''
            body = stripped
            for candidate in ('- ', '* ', '> '):
                if body.startswith(candidate):
                    marker = candidate
                    body = body[len(candidate):]
                    break
            if body.startswith('#') or body.startswith('|'):
                translated = translate_block(line, target, cache)
                if translated is None:
                    return None
                out.append(translated)
                continue
            translated = translate_block(body, target, cache)
            if translated is None:
                return None
            out.append(f'{prefix}{marker}{translated}')
            continue
        translated = translate_block(line, target, cache)
        if translated is None:
            return None
        out.append(translated)
    return '\n'.join(out) + ('\n' if text.endswith('\n') else '')


def run(target: str, locale: str, limit: int) -> None:
    dst_root = Path(f'docs-site/i18n/{locale}/docusaurus-plugin-content-docs/current')
    cache = load_cache()
    done = 0
    for src in sorted(SRC.rglob('*.md')):
        rel = src.relative_to(SRC)
        dst = dst_root / rel
        if dst.exists():
            continue
        if done >= limit:
            print(f'[{target}] 达到本轮上限 {limit}')
            break
        translated = translate_markdown(src.read_text(encoding='utf-8'), target, cache)
        save_cache(cache)
        if translated is None:
            print(f'[{target}] 配额用尽，已完成 {done} 篇')
            return
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(translated, encoding='utf-8', newline='\n')
        done += 1
        print(f'[{target}] {rel} ✓')
    print(f'[{target}] 本轮完成 {done} 篇')


if __name__ == '__main__':
    import sys

    target = sys.argv[1] if len(sys.argv) > 1 else 'ko'
    locale = {'ko': 'ko', 'ja': 'ja', 'fr': 'fr', 'de': 'de'}[target]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    run(target, locale, limit)
