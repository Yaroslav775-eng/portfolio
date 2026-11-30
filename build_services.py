# -*- coding: utf-8 -*-
"""Собирает страницы «Послуги» (UA и EN) из шаблона solutions-страницы. Без цен."""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

SITE = 'https://yaroslav775-eng.github.io/portfolio'
TEMPLATE = Path('solutions/ua-click-fraud-protection.html')
tmp = TEMPLATE.read_text(encoding='utf-8')
style = re.search(r'<style>(.*?)</style>', tmp, re.S).group(1)

AUTHOR = {'@type': 'Person', 'name': 'Yaroslav Zhakun', 'url': SITE + '/',
          'sameAs': ['https://www.linkedin.com/in/iaroslav-zhakun-399550271/', 'https://t.me/Yaroslav797']}

UA_FAQ = [
    ('Скільки це коштує?',
     'Залежить від кількості кампаній, ринків і того, скільки доведеться робити руками. Після короткого брифу називаю фіксовану суму під конкретний обсяг — без «від» і доплат по ходу.'),
    ('Скільки триває аудит?',
     'Три-п’ять робочих днів з моменту, коли є доступи. Якщо акаунтів кілька або є кілька ринків — довше, термін узгоджуємо до старту.'),
    ('Що я отримаю на виході?',
     'Документ: перелік проблем за впливом на прибуток, розрахунки, і план дій на 30 / 60 / 90 днів. Без «загальних рекомендацій» — кожен пункт з цифрами й пріоритетом.'),
    ('Чи потрібен доступ до рекламного акаунта?',
     'Для аудиту достатньо read-only. Для ведення — доступ із правом редагування, але акаунт лишається вашим: ви бачите всі зміни в історії.'),
    ('З якими нішами ви працюєте?',
     'E-commerce (Shopping, PMax, Merchant Center), B2B lead generation і локальні сервіси. За iGaming, нутру й арбітраж не беруся — це інша економіка.'),
    ('Хто фактично робить роботу?',
     'Я особисто. Веду 5–10 акаунтів одночасно, без передачі джунам і посередників.'),
    ('Як почати?',
     'Написати в Telegram або залишити контакти в калькуляторі на портфоліо — відповім протягом 24 годин.'),
]

EN_FAQ = [
    ('How much does it cost?',
     'It depends on the number of campaigns, markets and how much has to be done manually. After a short brief I quote a fixed price for the scope — no "starting from" and no surprise add-ons.'),
    ('How long does an audit take?',
     'Three to five business days once access is in place. Multiple accounts or markets take longer; we agree on the timeline before the start.'),
    ('What exactly do I get?',
     'A document: issues ranked by profit impact, calculations, and a 30 / 60 / 90 day action plan. No generic advice — every item comes with numbers and a priority.'),
    ('Do you need access to my ad account?',
     'For an audit, read-only access is enough. For management, edit access is needed — but the account stays yours and you see every change in the history.'),
    ('Which niches do you work with?',
     'E-commerce (Shopping, PMax, Merchant Center), B2B lead generation and local services. I do not take iGaming, nutra or arbitrage — different economics.'),
    ('Who actually does the work?',
     'I do. I run 5–10 accounts at a time, with no handover to juniors or subcontractors.'),
    ('How do we start?',
     'Message me on Telegram or leave your contact in the calculator on the portfolio — I reply within 24 hours.'),
]

UA_SERVICES = [
    ('Аудит Google Ads',
     'Акаунт працює, але ROAS або CPA не сходяться з економікою. Потрібно зрозуміти, де гроші витікають, перш ніж збільшувати бюджет.',
     ['структура кампаній і логіка розподілу бюджету',
      'семантика, типи відповідності, мінус-слова',
      'ставки й стратегії призначення ставок',
      'фіди, Merchant Center, Custom Labels',
      'трекінг подій і якість даних у GA4',
      'конкуренція кампаній між собою'],
     '3–5 робочих днів',
     'Документ із проблемами за впливом, розрахунками та планом на 30 / 60 / 90 днів.'),
    ('Трекінг і аналітика',
     'Реклама працює, але незрозуміло, які кампанії приносять замовлення: події не налаштовані, конверсії дублюються, CRM і Google Ads живуть окремо.',
     ['GA4 і GTM: події, мікро-конверсії, e-commerce tracking',
      'офлайн-конверсії та зв’язка з CRM',
      'перевірка якості даних: дублі, пропуски, self-referrals',
      'дашборд у Looker Studio для власника бізнесу'],
     '5–7 робочих днів',
     'Налаштований трекінг, перевірений на реальних замовленнях, і дашборд, який не треба збирати руками.'),
    ('Ведення кампаній',
     'Потрібен спеціаліст, який відповідає за результат, а не за звіт про кліки.',
     ['Search, Shopping, Performance Max, DSA',
      'пріоритизація товарів і ставок за маржею',
      'тести й контроль канібалізації між кампаніями',
      'щомісячна звітність бізнес-метриками: ROAS, CPA, виручка'],
     'місячний цикл, від 20 годин на місяць',
     'Керований акаунт і зрозуміла модель масштабування: що можна розширювати, а де зростання шкодить економіці.'),
    ('Автоматизація',
     'Рутина з’їдає час: звіти збираються руками, бюджет контролюється очима, частину даних неможливо дістати через API.',
     ['Google Ads Scripts: звіти, контроль бюджету, алерти',
      'Python + API: вивантаження, сверки, аналіз search terms',
      'браузерна автоматизація там, де немає API',
      'LLM-пайплайни: аудит GTM/GA4, підготовка звітів'],
     'залежить від задачі',
     'Рішення, яке працює без вас: алерти приходять самі, звіти збираються за розкладом.'),
]

EN_SERVICES = [
    ('Google Ads audit',
     'The account is running but ROAS or CPA does not match the unit economics. You need to see where money leaks before increasing budget.',
     ['campaign structure and budget allocation logic',
      'keywords, match types, negative keywords',
      'bids and bidding strategies',
      'feeds, Merchant Center, Custom Labels',
      'event tracking and GA4 data quality',
      'cannibalization between campaigns'],
     '3–5 business days',
     'A document with issues ranked by impact, calculations, and a 30 / 60 / 90 day plan.'),
    ('Tracking and analytics',
     'Ads run, but it is unclear which campaigns bring orders: events are missing, conversions are duplicated, CRM and Google Ads live apart.',
     ['GA4 and GTM: events, micro-conversions, e-commerce tracking',
      'offline conversions and CRM feedback loop',
      'data quality checks: duplicates, gaps, self-referrals',
      'Looker Studio dashboard for the business owner'],
     '5–7 business days',
     'Tracking verified against real orders, plus a dashboard that does not have to be assembled by hand.'),
    ('Campaign management',
     'You need someone accountable for the result, not for a click report.',
     ['Search, Shopping, Performance Max, DSA',
      'product and bid prioritization by margin',
      'tests and cannibalization control between campaigns',
      'monthly reporting in business metrics: ROAS, CPA, revenue'],
     'monthly cycle, from 20 hours per month',
     'A managed account and a clear scaling model: what can be expanded and where growth hurts economics.'),
    ('Automation',
     'Routine eats time: reports are built by hand, budget is watched manually, some data cannot be pulled through the API.',
     ['Google Ads Scripts: reports, budget control, alerts',
      'Python + API: exports, reconciliations, search term analysis',
      'browser automation where no API exists',
      'LLM pipelines: GTM/GA4 audit, report drafting'],
     'depends on the task',
     'A solution that runs without you: alerts arrive on their own, reports build on schedule.'),
]


def head(title, desc, canonical, uk_url, en_url, locale):
    return f'''<!DOCTYPE html>
<html lang="{'uk' if locale == 'uk_UA' else 'en'}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
    <link rel="alternate" hreflang="uk" href="{uk_url}">
    <link rel="alternate" hreflang="en" href="{en_url}">
    <link rel="alternate" hreflang="x-default" href="{en_url}">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:locale" content="{locale}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@400;700;900&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
    <style>{style}</style>
</head>
'''


def faq_json(faq, page_url, lang):
    return {
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        'inLanguage': lang,
        'mainEntity': [
            {'@type': 'Question', 'name': q,
             'acceptedAnswer': {'@type': 'Answer', 'text': a}}
            for q, a in faq
        ],
        'url': page_url,
    }


def service_json(name, desc, page_url, lang):
    return {
        '@context': 'https://schema.org',
        '@type': 'Service',
        'name': name,
        'serviceType': 'Google Ads management, audit, tracking and automation',
        'description': desc,
        'provider': AUTHOR,
        'areaServed': [{'@type': 'Country', 'name': 'Ukraine'}, {'@type': 'Place', 'name': 'Remote / EU'}],
        'url': page_url,
        'inLanguage': lang,
    }


def build(lang):
    if lang == 'uk':
        services, faq = UA_SERVICES, UA_FAQ
        page_url = SITE + '/solutions/ua-services.html'
        en_url = SITE + '/solutions/services.html'
        title = 'Послуги: аудит Google Ads, трекінг, ведення кампаній | Ярослав Жакун'
        desc = ('Аудит Google Ads, налаштування трекінгу GA4/GTM, ведення кампаній і автоматизація звітності. '
                'E-commerce та B2B lead generation, робота особисто, без передачі джунам.')
        h1 = 'Послуги: від аудиту до ведення Google Ads'
        summary = ('Коротко: чотири напрямки — аудит акаунта, трекінг GA4/GTM, ведення кампаній і автоматизація. '
                   'Працюю з e-commerce та B2B lead generation, особисто, 5–10 акаунтів одночасно. '
                   'Вартість залежить від обсягу акаунта й обговорюється після короткого брифу.')
        process_title = 'Як проходить робота'
        process = [
            ('Бриф, 15 хвилин', 'Цілі, економіка, поточні метрики, що вже пробували.'),
            ('Доступ read-only', 'Акаунт Google Ads, GA4, Merchant Center — дивлюсь дані, нічого не змінюю.'),
            ('Діагностика', 'Структура, семантика, ставки, фіди, трекінг, конкуренція кампаній.'),
            ('План із пріоритетами', 'Що дає найбільший ефект за найменший час, з розрахунками.'),
            ('Впровадження і звіт', 'Роблю або передаю команді; далі — метрики в динаміці.'),
        ]
        notfor_title = 'З чим не працюю'
        notfor = 'iGaming, нутра, арбітраж і «сірі» вертикалі — інша економіка й інші методи. Якщо потрібен саме такий досвід, я не найкращий вибір.'
        faq_title = 'Часті питання'
        cta = 'Написати в Telegram'
        back = '← Портфоліо'
        cases_link = ('Дивитись кейси з цифрами', '../ua.html#cases')
        lang_code = 'uk'
    else:
        services, faq = EN_SERVICES, EN_FAQ
        page_url = SITE + '/solutions/services.html'
        en_url = page_url
        title = 'Services: Google Ads audit, tracking, campaign management | Iaroslav Zhakun'
        desc = ('Google Ads audit, GA4/GTM tracking setup, campaign management and reporting automation. '
                'E-commerce and B2B lead generation, hands-on work with no handover to juniors.')
        h1 = 'Services: from audit to running Google Ads'
        summary = ('Short version: four tracks — account audit, GA4/GTM tracking, campaign management and automation. '
                   'I work with e-commerce and B2B lead generation personally, 5–10 accounts at a time. '
                   'Pricing depends on the account scope and is agreed after a short brief.')
        process_title = 'How the work goes'
        process = [
            ('Brief, 15 minutes', 'Goals, unit economics, current metrics, what has already been tried.'),
            ('Read-only access', 'Google Ads, GA4, Merchant Center — I look at data and change nothing.'),
            ('Diagnostics', 'Structure, keywords, bids, feeds, tracking, campaign cannibalization.'),
            ('Prioritized plan', 'What gives the biggest effect for the least time, with calculations.'),
            ('Implementation and report', 'I do it or hand over to your team; then metrics over time.'),
        ]
        notfor_title = 'What I do not take'
        notfor = 'iGaming, nutra, arbitrage and grey verticals — different economics and different methods. If that is the experience you need, I am not the best fit.'
        faq_title = 'Frequently asked'
        cta = 'Message on Telegram'
        back = '← Portfolio'
        cases_link = ('See cases with numbers', '../')
        lang_code = 'en'

    body = [f'''<body>
    <nav class="report-nav">
        <div class="container">
            <a href="../{'ua.html' if lang == 'uk' else ''}" class="back-link">{back}</a>
            <a href="https://t.me/Yaroslav797" target="_blank" class="back-link" style="color: var(--accent-brand);">Telegram ↗</a>
        </div>
    </nav>

    <article class="report-article">
        <header class="report-header">
            <span class="report-category">{'Послуги' if lang == 'uk' else 'Services'}</span>
            <h1 class="report-title">{h1}</h1>
            <div class="ai-summary"><strong>{'Коротко:' if lang == 'uk' else 'Short version:'}</strong> {summary}</div>
        </header>

        <div class="report-body">''']

    for name, who, includes, timeline, result in services:
        items = ''.join(f'<li>{i}</li>' for i in includes)
        body.append(f'''
            <h2>{name}</h2>
            <p>{who}</p>
            <p><strong>{'Що входить:' if lang == 'uk' else 'What is included:'}</strong></p>
            <ul>{items}</ul>
            <p><strong>{'Термін:' if lang == 'uk' else 'Timeline:'}</strong> {timeline}</p>
            <p><strong>{'Результат:' if lang == 'uk' else 'Deliverable:'}</strong> {result}</p>''')

    steps = ''.join(
        f'<li><strong>{t}.</strong> {d}</li>' for t, d in process
    )
    body.append(f'''
            <h2>{process_title}</h2>
            <ol>{steps}</ol>

            <h2>{notfor_title}</h2>
            <p>{notfor}</p>

            <h2>{faq_title}</h2>''')

    for q, a in faq:
        body.append(f'''
            <p><strong>{q}</strong><br>{a}</p>''')

    body.append(f'''
        </div>

        <div class="report-cta">
            <p><a href="https://t.me/Yaroslav797" target="_blank">{cta} ↗</a></p>
            <p><a href="{cases_link[1]}">{cases_link[0]} →</a></p>
        </div>
    </article>
''')

    ld = [service_json(h1, desc, page_url, lang_code), faq_json(faq, page_url, lang_code),
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Portfolio', 'item': SITE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': h1, 'item': page_url}]}]
    for block in ld:
        body.append('<script type="application/ld+json">\n' + json.dumps(block, ensure_ascii=False, indent=1) + '\n</script>\n')

    body.append('</body>\n</html>\n')

    out = head(title, desc, page_url, SITE + '/solutions/ua-services.html', SITE + '/solutions/services.html',
               'uk_UA' if lang == 'uk' else 'en_US') + '\n'.join(body)
    path = Path('solutions/ua-services.html' if lang == 'uk' else 'solutions/services.html')
    path.write_text(out, encoding='utf-8')
    print(path, len(out), 'символов')


build('uk')
build('en')
