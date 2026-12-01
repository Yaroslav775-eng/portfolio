# -*- coding: utf-8 -*-
"""Собирает страницы «Послуги» (UA и EN): компактная издательская вёрстка, без цен."""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

SITE = 'https://yaroslav775-eng.github.io/portfolio'
TEMPLATE = Path('solutions/ua-click-fraud-protection.html')
tmp = TEMPLATE.read_text(encoding='utf-8')
base_style = re.search(r'<style>(.*?)</style>', tmp, re.S).group(1)

EXTRA_CSS = '''
    /* ── services page ─────────────────────────────────────────── */
    .svc { border-top: 2px solid #111; padding-top: 26px; margin: 44px 0 0; }
    .svc-head { display: flex; align-items: baseline; gap: 14px; margin-bottom: 10px; }
    .svc-num { font-family: var(--font-sans); font-size: .72rem; font-weight: 600; letter-spacing: .14em; color: #999; }
    .report-body .svc h2 { font-size: 1.65rem; margin: 0; line-height: 1.2; }
    .report-body .svc-lead { font-size: 1rem; line-height: 1.55; color: #444; margin: 0 0 14px; }
    .svc-list { font-family: var(--font-sans); font-size: .95rem; line-height: 1.5; margin: 0 0 18px; padding-left: 20px; color: #222; }
    .svc-list li { margin-bottom: 5px; }
    .svc-meta { display: grid; grid-template-columns: 1fr 1fr; gap: 14px 28px; margin: 0; font-family: var(--font-sans); }
    .svc-meta div { border-left: 3px solid #111; padding-left: 12px; }
    .svc-meta dt { font-size: .68rem; letter-spacing: .1em; text-transform: uppercase; color: #888; margin-bottom: 4px; }
    .svc-meta dd { margin: 0; font-size: .92rem; line-height: 1.45; color: #111; }
    .report-body .svc-label { font-family: var(--font-sans); font-size: .72rem; letter-spacing: .1em; text-transform: uppercase; color: #888; margin: 0 0 8px; }
    .report-body h2.plain { font-size: 1.65rem; margin: 56px 0 16px; }
    .steps { list-style: none; padding: 0; margin: 0; font-family: var(--font-sans); }
    .steps li { display: flex; gap: 14px; padding: 12px 0; border-bottom: 1px solid #e3e3e3; font-size: .98rem; line-height: 1.5; }
    .steps .n { font-size: .72rem; font-weight: 600; color: #999; letter-spacing: .1em; min-width: 22px; padding-top: 3px; }
    .faq-item { border-bottom: 1px solid #e3e3e3; padding: 16px 0; }
    .report-body .faq-item .q { font-family: var(--font-sans); font-weight: 600; font-size: 1rem; margin: 0 0 6px; color: #111; }
    .report-body .faq-item .a { font-family: var(--font-sans); font-size: .95rem; line-height: 1.55; color: #444; margin: 0; }
    .report-body .notfor { font-family: var(--font-sans); font-size: .95rem; line-height: 1.55; color: #444; background: #f6f4ef; border-left: 3px solid #111; padding: 16px 18px; margin: 0; }

    .report-cta a { color: #fff; text-decoration: none; font-family: var(--font-sans); font-weight: 600; font-size: 1rem; border-bottom: 1px solid rgba(255,255,255,.45); padding-bottom: 2px; }
    .report-cta a:hover { border-bottom-color: #fff; }
    .report-cta p { margin: 0 0 14px; }
    .report-cta p:last-child { margin-bottom: 0; }
    @media (max-width: 640px) { .svc-meta { grid-template-columns: 1fr; } }
'''

AUTHOR = {'@type': 'Person', 'name': 'Yaroslav Zhakun', 'url': SITE + '/',
          'sameAs': ['https://www.linkedin.com/in/iaroslav-zhakun-399550271/', 'https://t.me/Yaroslav797']}

UA = dict(
    lang='uk',
    page='solutions/ua-services.html',
    title='Послуги: аудит Google Ads, трекінг, ведення кампаній | Ярослав Жакун',
    desc=('Аудит Google Ads, налаштування трекінгу GA4/GTM, ведення кампаній і автоматизація звітності. '
          'E-commerce та B2B lead generation, робота особисто, без передачі джунам.'),
    h1='Послуги: від аудиту до ведення Google Ads',
    summary=('Чотири напрямки: аудит акаунта, трекінг GA4/GTM, ведення кампаній і автоматизація. Працюю з e-commerce '
             'та B2B lead generation особисто, 5–10 акаунтів одночасно. Вартість залежить від обсягу акаунта й '
             'обговорюється після короткого брифу.'),
    includes='Що входить',
    timeline='Термін',
    result='Результат',
    process_title='Як проходить робота',
    notfor_title='З чим не працюю',
    faq_title='Часті питання',
    cta='Написати в Telegram',
    back='← Портфоліо',
    cases=('Дивитись кейси з цифрами', '../ua.html#cases'),
    nav_other='English ↗',
)

EN = dict(
    lang='en',
    page='solutions/services.html',
    title='Services: Google Ads audit, tracking, campaign management | Iaroslav Zhakun',
    desc=('Google Ads audit, GA4/GTM tracking setup, campaign management and reporting automation. '
          'E-commerce and B2B lead generation, hands-on work with no handover to juniors.'),
    h1='Services: from audit to running Google Ads',
    summary=('Four tracks: account audit, GA4/GTM tracking, campaign management and automation. I work with e-commerce '
             'and B2B lead generation personally, 5–10 accounts at a time. Pricing depends on the account scope and '
             'is agreed after a short brief.'),
    includes='What is included',
    timeline='Timeline',
    result='Deliverable',
    process_title='How the work goes',
    notfor_title='What I do not take',
    faq_title='Frequently asked',
    cta='Message on Telegram',
    back='← Portfolio',
    cases=('See cases with numbers', '../'),
    nav_other='Українською ↗',
)

SERVICES = {
    'uk': [
        ('Аудит Google Ads', 'Акаунт працює, але ROAS або CPA не сходяться з економікою. Потрібно побачити, де витікають гроші, перш ніж збільшувати бюджет.',
         ['структура кампаній і логіка розподілу бюджету', 'семантика, типи відповідності, мінус-слова',
          'ставки й стратегії призначення ставок', 'фіди, Merchant Center, Custom Labels',
          'трекінг подій і якість даних у GA4', 'конкуренція кампаній між собою'],
         '3–5 робочих днів', 'PDF-звіт: одна сторінка висновків, таблиця знахідок із пріоритетом і оцінкою впливу на прибуток, план на 30 / 60 / 90 днів'),
        ('Трекінг і аналітика', 'Реклама працює, але незрозуміло, які кампанії приносять замовлення: події не налаштовані, конверсії дублюються, CRM і Google Ads живуть окремо.',
         ['GA4 і GTM: події, мікро-конверсії, e-commerce tracking', 'офлайн-конверсії та зв’язка з CRM',
          'перевірка якості даних: дублі, пропуски, self-referrals', 'дашборд у Looker Studio для власника бізнесу'],
         '5–7 робочих днів', 'карта подій у GA4/GTM і перевірка на реальних замовленнях; за потреби — односторінковий дашборд у Looker Studio: витрати, конверсії, CPA/ROAS по кампаніях'),
        ('Ведення кампаній', 'Потрібен спеціаліст, який відповідає за результат, а не за звіт про кліки.',
         ['Search, Shopping, Performance Max, DSA', 'пріоритизація товарів і ставок за маржею',
          'тести й контроль канібалізації між кампаніями', 'щомісячна звітність бізнес-метриками: ROAS, CPA, виручка'],
         'місячний цикл, від 20 годин на місяць', 'щомісячний звіт (витрати, конверсії, CPA/ROAS, що змінили і чому) + план на наступний місяць; модель масштабування: що розширювати, а де зростання шкодить економіці'),
        ('Автоматизація', 'Рутина з’їдає час: звіти збираються руками, бюджет контролюється очима, частину даних неможливо дістати через API.',
         ['Google Ads Scripts: звіти, контроль бюджету, алерти', 'Python + API: вивантаження, сверки, аналіз search terms',
          'браузерна автоматизація там, де немає API', 'LLM-пайплайни: аудит GTM/GA4, підготовка звітів'],
         'залежить від задачі', 'скрипт або пайплайн у вашому акаунті + коротка інструкція; алерти приходять у Telegram або на пошту за розкладом'),
    ],
    'en': [
        ('Google Ads audit', 'The account runs but ROAS or CPA does not match the unit economics. You need to see where money leaks before increasing budget.',
         ['campaign structure and budget allocation logic', 'keywords, match types, negative keywords',
          'bids and bidding strategies', 'feeds, Merchant Center, Custom Labels',
          'event tracking and GA4 data quality', 'cannibalization between campaigns'],
         '3–5 business days', 'PDF report: one page of conclusions, findings table with priority and profit impact, and a 30 / 60 / 90 day plan'),
        ('Tracking and analytics', 'Ads run, but it is unclear which campaigns bring orders: events are missing, conversions are duplicated, CRM and Google Ads live apart.',
         ['GA4 and GTM: events, micro-conversions, e-commerce tracking', 'offline conversions and CRM feedback loop',
          'data quality checks: duplicates, gaps, self-referrals', 'Looker Studio dashboard for the business owner'],
         '5–7 business days', 'event map in GA4/GTM verified against real orders; optionally a one-page Looker Studio dashboard: spend, conversions, CPA/ROAS by campaign'),
        ('Campaign management', 'You need someone accountable for the result, not for a click report.',
         ['Search, Shopping, Performance Max, DSA', 'product and bid prioritization by margin',
          'tests and cannibalization control between campaigns', 'monthly reporting in business metrics: ROAS, CPA, revenue'],
         'monthly cycle, from 20 hours per month', 'monthly report (spend, conversions, CPA/ROAS, what changed and why) plus next-month plan; a scaling model: what to expand and where growth hurts economics'),
        ('Automation', 'Routine eats time: reports are built by hand, budget is watched manually, some data cannot be pulled through the API.',
         ['Google Ads Scripts: reports, budget control, alerts', 'Python + API: exports, reconciliations, search term analysis',
          'browser automation where no API exists', 'LLM pipelines: GTM/GA4 audit, report drafting'],
         'depends on the task', 'a script or pipeline in your account plus a short how-to; alerts arrive in Telegram or email on schedule'),
    ],
}

PROCESS = {
    'uk': [('Бриф, 15 хвилин', 'Цілі, економіка, поточні метрики, що вже пробували.'),
           ('Доступ read-only', 'Google Ads, GA4, Merchant Center — дивлюсь дані, нічого не змінюю.'),
           ('Діагностика', 'Структура, семантика, ставки, фіди, трекінг, конкуренція кампаній.'),
           ('План із пріоритетами', 'Що дає найбільший ефект за найменший час, з розрахунками.'),
           ('Впровадження і звіт', 'Роблю або передаю команді; далі — метрики в динаміці.')],
    'en': [('Brief, 15 minutes', 'Goals, unit economics, current metrics, what has already been tried.'),
           ('Read-only access', 'Google Ads, GA4, Merchant Center — I look at data and change nothing.'),
           ('Diagnostics', 'Structure, keywords, bids, feeds, tracking, campaign cannibalization.'),
           ('Prioritized plan', 'What gives the biggest effect for the least time, with calculations.'),
           ('Implementation and report', 'I do it or hand over to your team; then metrics over time.')],
}

NOTFOR = {
    'uk': 'iGaming, нутра, арбітраж і «сірі» вертикалі — інша економіка й інші методи. Якщо потрібен саме такий досвід, я не найкращий вибір.',
    'en': 'iGaming, nutra, arbitrage and grey verticals — different economics and different methods. If that is the experience you need, I am not the best fit.',
}

FAQ = {
    'uk': [
        ('Скільки це коштує?', 'Залежить від кількості кампаній, ринків і того, скільки доведеться робити руками. Після короткого брифу називаю фіксовану суму під конкретний обсяг.'),
        ('Скільки триває аудит?', 'Три-п’ять робочих днів з моменту, коли є доступи. Кілька акаунтів або ринків — довше, термін узгоджуємо до старту.'),
        ('Що я отримаю на виході?', 'Документ: проблеми за впливом на прибуток, розрахунки й план на 30 / 60 / 90 днів. Кожен пункт із цифрами й пріоритетом.'),
        ('Чи потрібен доступ до акаунта?', 'Для аудиту достатньо read-only. Для ведення — доступ із правом редагування; акаунт лишається вашим, усі зміни видно в історії.'),
        ('З якими нішами працюєте?', 'E-commerce (Shopping, PMax, Merchant Center), B2B lead generation і локальні сервіси. iGaming, нутру й арбітраж не беру.'),
        ('Хто фактично робить роботу?', 'Я особисто. Веду 5–10 акаунтів одночасно, без передачі джунам і посередників.'),
        ('Як почати?', 'Написати в Telegram або залишити контакти в калькуляторі на портфоліо — відповім протягом 24 годин.'),
    ],
    'en': [
        ('How much does it cost?', 'It depends on the number of campaigns, markets and how much has to be done manually. After a short brief I quote a fixed price for the scope.'),
        ('How long does an audit take?', 'Three to five business days once access is in place. Multiple accounts or markets take longer; we agree on the timeline before the start.'),
        ('What exactly do I get?', 'A document: issues ranked by profit impact, calculations, and a 30 / 60 / 90 day action plan. Every item comes with numbers and a priority.'),
        ('Do you need access to my ad account?', 'For an audit, read-only access is enough. For management, edit access is needed; the account stays yours and every change is visible in the history.'),
        ('Which niches do you work with?', 'E-commerce (Shopping, PMax, Merchant Center), B2B lead generation and local services. I do not take iGaming, nutra or arbitrage.'),
        ('Who actually does the work?', 'I do. I run 5–10 accounts at a time, with no handover to juniors or subcontractors.'),
        ('How do we start?', 'Message me on Telegram or leave your contact in the calculator on the portfolio — I reply within 24 hours.'),
    ],
}


def build(cfg: dict) -> None:
    lang = cfg['lang']
    page_url = SITE + '/' + cfg['page']
    uk_url = SITE + '/solutions/ua-services.html'
    en_url = SITE + '/solutions/services.html'
    locale = 'uk_UA' if lang == 'uk' else 'en_US'

    head = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{cfg['title']}</title>
    <meta name="description" content="{cfg['desc']}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{page_url}">
    <link rel="alternate" hreflang="uk" href="{uk_url}">
    <link rel="alternate" hreflang="en" href="{en_url}">
    <link rel="alternate" hreflang="x-default" href="{en_url}">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{cfg['title']}">
    <meta property="og:description" content="{cfg['desc']}">
    <meta property="og:url" content="{page_url}">
    <meta property="og:locale" content="{locale}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@400;700;900&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
    <style>{base_style}{EXTRA_CSS}</style>
</head>
'''

    parts = [head, f'''<body>
    <nav class="report-nav">
        <div class="container">
            <a href="../{'ua.html' if lang == 'uk' else ''}" class="back-link">{cfg['back']}</a>
            <a href="{'services.html' if lang == 'uk' else 'ua-services.html'}" class="back-link">{cfg['nav_other']}</a>
            <a href="https://t.me/Yaroslav797" target="_blank" class="back-link" style="color: var(--accent-brand);">Telegram ↗</a>
        </div>
    </nav>

    <article class="report-article">
        <header class="report-header">
            <span class="report-category">{'Послуги' if lang == 'uk' else 'Services'}</span>
            <h1 class="report-title">{cfg['h1']}</h1>
            <div class="ai-summary"><strong>{'Коротко:' if lang == 'uk' else 'Short version:'}</strong> {cfg['summary']}</div>
        </header>

        <div class="report-body">''']

    for i, (name, lead, includes, timeline, result) in enumerate(SERVICES[lang], start=1):
        items = ''.join(f'<li>{x}</li>' for x in includes)
        parts.append(f'''
            <section class="svc">
                <div class="svc-head"><span class="svc-num">{i:02d}</span><h2>{name}</h2></div>
                <p class="svc-lead">{lead}</p>
                <p class="svc-label">{cfg['includes']}</p>
                <ul class="svc-list">{items}</ul>
                <dl class="svc-meta">
                    <div><dt>{cfg['timeline']}</dt><dd>{timeline}</dd></div>
                    <div><dt>{cfg['result']}</dt><dd>{result}</dd></div>
                </dl>
            </section>''')

    steps = ''.join(f'<li><span class="n">{j:02d}</span><span><strong>{t}.</strong> {d}</span></li>'
                    for j, (t, d) in enumerate(PROCESS[lang], start=1))
    parts.append(f'''
            <h2 class="plain">{cfg['process_title']}</h2>
            <ol class="steps">{steps}</ol>

            <h2 class="plain">{cfg['notfor_title']}</h2>
            <p class="notfor">{NOTFOR[lang]}</p>

            <h2 class="plain">{cfg['faq_title']}</h2>''')

    for q, a in FAQ[lang]:
        parts.append(f'''
            <div class="faq-item">
                <p class="q">{q}</p>
                <p class="a">{a}</p>
            </div>''')

    parts.append(f'''
        </div>

        <div class="report-cta">
            <p><a href="https://t.me/Yaroslav797" target="_blank">{cfg['cta']} ↗</a></p>
            <p><a href="{cfg['cases'][1]}">{cfg['cases'][0]} →</a></p>
        </div>
    </article>
''')

    ld = [
        {'@context': 'https://schema.org', '@type': 'Service', 'name': cfg['h1'],
         'serviceType': 'Google Ads audit, management, tracking and automation',
         'description': cfg['desc'], 'provider': AUTHOR,
         'areaServed': [{'@type': 'Country', 'name': 'Ukraine'}, {'@type': 'Place', 'name': 'Remote / EU'}],
         'url': page_url, 'inLanguage': lang},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'url': page_url,
         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                        for q, a in FAQ[lang]]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Portfolio', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': cfg['h1'], 'item': page_url}]},
    ]
    for block in ld:
        parts.append('<script type="application/ld+json">\n' + json.dumps(block, ensure_ascii=False, indent=1) + '\n</script>')

    parts.append('</body>\n</html>\n')
    out = '\n'.join(parts)
    Path(cfg['page']).write_text(out, encoding='utf-8')
    print(cfg['page'], len(out), 'символов')


build(UA)
build(EN)
