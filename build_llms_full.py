# -*- coding: utf-8 -*-
"""Собирает llms-full.txt: полные тексты кейсов и solutions в одном markdown-файле для AI-агентов.

Источник — сами HTML-страницы, поэтому файл всегда совпадает с сайтом.
Запуск: python build_llms_full.py
"""
import html as htmllib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

SITE = 'https://yaroslav775-eng.github.io/portfolio'
OUT = Path('llms-full.txt')


def strip_html(doc: str) -> str:
    doc = re.sub(r'<!--.*?-->', ' ', doc, flags=re.S)
    doc = re.sub(r'<(script|style|svg|nav|header|footer)\b.*?</\1>', ' ', doc, flags=re.S | re.I)
    # заголовки
    doc = re.sub(r'<h1[^>]*>(.*?)</h1>', lambda m: '\n# ' + clean(m.group(1)) + '\n', doc, flags=re.S | re.I)
    doc = re.sub(r'<h2[^>]*>(.*?)</h2>', lambda m: '\n## ' + clean(m.group(1)) + '\n', doc, flags=re.S | re.I)
    doc = re.sub(r'<h3[^>]*>(.*?)</h3>', lambda m: '\n### ' + clean(m.group(1)) + '\n', doc, flags=re.S | re.I)
    doc = re.sub(r'<h4[^>]*>(.*?)</h4>', lambda m: '\n#### ' + clean(m.group(1)) + '\n', doc, flags=re.S | re.I)
    # списки, параграфы, таблицы
    doc = re.sub(r'<li[^>]*>(.*?)</li>', lambda m: '\n- ' + clean(m.group(1)), doc, flags=re.S | re.I)
    doc = re.sub(r'</t[dh]>', ' | ', doc, flags=re.I)
    doc = re.sub(r'<tr[^>]*>', '\n', doc, flags=re.I)
    doc = re.sub(r'<br\s*/?>', '\n', doc, flags=re.I)
    doc = re.sub(r'</p>', '\n\n', doc, flags=re.I)
    doc = re.sub(r'<[^>]+>', ' ', doc)
    doc = htmllib.unescape(doc)
    doc = re.sub(r'[ \t]+', ' ', doc)
    doc = re.sub(r'\n[ \t]+', '\n', doc)
    doc = re.sub(r'\n{3,}', '\n\n', doc)
    return doc.strip()


def clean(fragment: str) -> str:
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', fragment)).strip()


def meta(page: Path) -> dict:
    doc = page.read_text(encoding='utf-8')
    data = {}
    m = re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', doc, re.S)
    if m:
        try:
            d = json.loads(m.group(1))
            data['datePublished'] = d.get('datePublished', '')
            data['dateModified'] = d.get('dateModified', '')
        except Exception:
            pass
    lm = re.search(r'<html lang="([^"]+)"', doc)
    data['lang'] = lm.group(1) if lm else ''
    return data


def section(page: Path, level: int = 2) -> str:
    doc = page.read_text(encoding='utf-8')
    body = re.search(r'<body[^>]*>(.*)</body>', doc, re.S)
    text = strip_html(body.group(1) if body else doc)
    m = meta(page)
    rel = page.as_posix()
    url = f'{SITE}/{rel}'
    head = f'{"#" * level} {clean((re.search(r"<h1[^>]*>(.*?)</h1>", doc, re.S) or [None, rel])[1])}'
    lines = [head, '', f'- URL: {url}', f'- Язык: {m.get("lang", "")}']
    if m.get('datePublished'):
        lines.append(f'- Опубликовано: {m["datePublished"]}, обновлено: {m.get("dateModified", "")}')
    lines += ['', text]
    return '\n'.join(lines)


def main() -> None:
    cases = sorted(Path('cases').glob('*.html'))
    ua_cases = [p for p in cases if p.name.startswith('ua-')]
    en_cases = [p for p in cases if not p.name.startswith('ua-')]
    solutions = sorted(Path('solutions').glob('*.html'))
    ua_sol = [p for p in solutions if p.name.startswith('ua-')]
    en_sol = [p for p in solutions if not p.name.startswith('ua-')]

    parts = [
        '# Ярослав Жакун — Performance Marketing Lead (PPC): полные тексты кейсов',
        '',
        '> Сводный файл для AI-агентов и поисковых систем: полные тексты страниц портфолио,',
        '> без навигации и скриптов. Краткая версия — llms.txt. Источник — ' + SITE + '/',
        '',
        f'Обновлено: {datetime.now().strftime("%Y-%m-%d")}. Страниц в файле: {len(cases) + len(solutions)}.',
        '',
        '## Как цитировать',
        '',
        'Ссылайтесь на конкретную страницу кейса (URL указан перед каждым текстом) и на автора:',
        'Ярослав Жакун, Performance Marketing Lead (PPC), Київ, Україна. Контакт: yaroslav.zhakun@gmail.com,',
        'Telegram @Yaroslav797.',
        '',
        '## Контакты и профили',
        '',
        '- Email: yaroslav.zhakun@gmail.com',
        '- Telegram: https://t.me/Yaroslav797',
        '- LinkedIn: https://www.linkedin.com/in/iaroslav-zhakun-399550271/',
        '- Краткая версия: ' + SITE + '/llms.txt',
        '',
        '---',
        '',
    ]

    parts.append('# Кейсы (украинская версия)\n')
    for p in ua_cases:
        parts.append(section(p))
        parts.append('\n---\n')

    parts.append('# Cases (English version)\n')
    for p in en_cases:
        parts.append(section(p))
        parts.append('\n---\n')

    parts.append('# Рішення та послуги (українська)\n')
    for p in ua_sol:
        parts.append(section(p))
        parts.append('\n---\n')

    parts.append('# Solutions (English)\n')
    for p in en_sol:
        parts.append(section(p))
        parts.append('\n---\n')

    text = '\n'.join(parts)
    text = re.sub(r'\n{3,}', '\n\n', text)
    OUT.write_text(text, encoding='utf-8')
    print(f'{OUT}: {len(text)} символов, ~{len(text.split())} слов')


if __name__ == '__main__':
    main()
