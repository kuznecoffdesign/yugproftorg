from pathlib import Path
from html import escape
from urllib.parse import quote
import json
import os
import re

root = Path(__file__).resolve().parent
os.chdir(root.parent)
dist = Path(os.environ.get('OUTPUT_DIR', 'dist'))
icons = json.loads((root / 'icons.json').read_text())
public_origin = os.environ.get('PUBLIC_ORIGIN', '').rstrip('/')
if public_origin:
    assert re.fullmatch(r'https://[a-zA-Z0-9.-]+', public_origin)
origin = public_origin or 'https://yugproftorg-supply-18.kuznecoff-design.chatgpt.site'
email = 'snab@ugproftorg.ru'
phone = '+79298192222'

# Confirm the operator's legal identity and actual data processing arrangements before public release.
operator_name = os.environ.get('OPERATOR_LEGAL_NAME', '').strip()
operator_inn = os.environ.get('OPERATOR_INN', '').strip()
operator_address = os.environ.get('OPERATOR_ADDRESS', '').strip()
legal_approved = os.environ.get('LEGAL_APPROVED') == '1' and all((operator_name,operator_inn,operator_address))
if public_origin and not legal_approved:
    raise RuntimeError('Confirm operator details and privacy documents before building the public site.')
operator_details = (f'{escape(operator_name)}, ИНН {escape(operator_inn)}, адрес: {escape(operator_address)}' if all((operator_name,operator_inn,operator_address)) else 'ЮгПрофТорг (коммерческое наименование; полное юридическое наименование, ИНН и адрес уточняются)')
legal_version = '21.12.2026'

pages = {
    'home': ('/', 'Поставка стройматериалов в Ростове-на-Дону | ЮгПрофТорг', 'Комплексное снабжение подрядчиков и застройщиков строительными материалами и оборудованием. Подбор по смете, комплектация, собственная доставка в Ростов-на-Дону, ЛНР и ДНР.', 'Главная'),
    'supply': ('/snabzhenie/', 'Комплектация и снабжение строительных объектов в Ростове-на-Дону | ЮгПрофТорг', 'Комплектация объектов строительными материалами по спецификациям. Подбор, согласование аналогов, расчёт стоимости, организация поставок по графику.', 'Снабжение'),
    'materials': ('/materials/', 'Строительные материалы и оборудование в Ростове | ЮгПрофТорг', 'Сухие смеси, плитка, кровля, окна, электрика, сантехника, генераторы, инструменты и крепёж. Поставка строительных материалов по заявке в Ростове-на-Дону.', 'Материалы'),
    'delivery': ('/dostavka/', 'Доставка стройматериалов на объект в Ростове-на-Дону | ЮгПрофТорг', 'Доставка стройматериалов собственным грузовым транспортом по Ростову-на-Дону, в ЛНР и ДНР. Стоимость рейса и график поставки по адресу объекта.', 'Доставка'),
    'about': ('/o-kompanii/', 'О компании ЮгПрофТорг — поставщик строительных материалов', 'ЮгПрофТорг — комплексное снабжение строительных объектов. Работаем с подрядчиками и застройщиками, комплектуем заявки и организуем доставку.', 'О компании'),
    'contact': ('/kontakty/', 'Контакты ЮгПрофТорг | Расчёт поставки стройматериалов', 'Телефон и электронная почта ЮгПрофТорг в Ростове-на-Дону. Отправьте спецификацию или обсудите закупку и доставку материалов на объект.', 'Контакты'),
    'privacy': ('/privacy/', 'Политика обработки персональных данных | ЮгПрофТорг', 'Порядок обработки персональных данных при обращениях в ЮгПрофТорг, права пользователей и способы связи.', 'Политика обработки персональных данных'),
    'consent': ('/consent/', 'Согласие на обработку персональных данных | ЮгПрофТорг', 'Условия согласия на обработку персональных данных для расчёта поставки и ответа на заявку.', 'Согласие на обработку персональных данных'),
}
legal_keys = {'privacy', 'consent'}
# Landing pages for commercially distinct directions, not a fictional SKU catalogue.
category_pages = {
    'plumbing': dict(url='/materials/santehnika/', name='Сантехника для объектов', h1='Поставка сантехники для строительных объектов', image='g3.webp', lead='Комплектуем заявки на сантехнические приборы, смесители и соединительные детали. Проверим марки и совместимость по вашей ведомости, согласуем стоимость и доставку.', items=[('Сантехнические приборы','Укажите тип прибора, модель, размеры и способ подключения.'),('Смесители','Уточните назначение, модель, тип установки и количество.'),('Соединительные детали','Передайте артикулы, диаметр, тип соединения и требования к совместимости.')], task='Сантехника и комплектующие', desc='Сантехника и комплектующие для подрядчиков в Ростове-на-Дону. Подбор по спецификации, проверка совместимости и расчёт поставки на объект.'),
    'electrical': dict(url='/materials/elektrika/', name='Электрика для объектов', h1='Поставка электрики для строительных объектов', image='g2.webp', lead='Поставляем кабели, установочные изделия и комплектующие по проектной спецификации. Проверим требуемые позиции и согласуем комплект до заказа.', items=[('Кабельная продукция','Марка, число жил, сечение, длина и требования проекта.'),('Установочные изделия','Модель, способ монтажа, количество и требования к исполнению.'),('Комплектующие и слаботочные системы','Укажите тип системы, артикулы, параметры и состав комплектации.')], task='Электрика и оборудование', desc='Поставка электрики для строительных организаций в Ростове-на-Дону: кабели, установочные изделия и комплектующие. Расчёт по проектной спецификации.'),
    'fasteners': dict(url='/materials/krepezh/', name='Крепёж для объектов', h1='Поставка крепежа и метизов для строительных объектов', image='drill.webp', lead='Подбираем крепёж по назначению, размерам и требованиям проекта. Можно передать общий список крепежа, инструмента и расходных материалов для расчёта одной поставки.', items=[('Саморезы','Укажите диаметр, длину, тип головки, материал и назначение.'),('Болты и гайки','Уточните размер резьбы, класс прочности, покрытие и количество.'),('Анкеры','Передайте тип основания, параметры крепления и требования проекта.')], task='Инструмент и крепёж', desc='Поставка крепежа и метизов для стройки в Ростове-на-Дону: саморезы, болты, гайки, анкеры. Подбор по характеристикам и расчёт по заявке.'),
}
for key,data in category_pages.items():
    pages[key] = (data['url'], data['name']+' в Ростове-на-Дону | ЮгПрофТорг', data['desc'], data['name'])
primary_keys = {'supply','materials','delivery','about','contact'}
groups = [
    ('Отделочные материалы', 'g0.webp', [
        ('smesi', 'Сухие строительные смеси', 'Штукатурки, шпаклёвки, плиточные клеи'),
        ('plitka', 'Керамическая плитка', 'Настенная и напольная плитка, керамогранит'),
        ('pokrytiya', 'Стеновые покрытия', 'Покрытия для внутренней отделки')]),
    ('Кровля и окна', 'roof-window.webp', [
        ('krovlya', 'Кровельные материалы', 'Листовые покрытия, доборные элементы'),
        ('okna', 'Окна', 'Оконные блоки по проектным размерам')]),
    ('Электрика и оборудование', 'g2.webp', [
        ('elektrika', 'Электрика', 'Кабели, установочные изделия, комплектующие'),
        ('slabotochka', 'Слаботочные системы', 'Компоненты по проектной спецификации'),
        ('generatory', 'Генераторы', 'Оборудование по требуемой мощности')]),
    ('Сантехника', 'g3.webp', [
        ('santehnika', 'Сантехника и комплектующие', 'Санитарные приборы, смесители, соединительные детали')]),
    ('Инструмент и крепёж', 'drill.webp', [
        ('instrument', 'Инструменты', 'Ручной и электроинструмент'),
        ('krepezh', 'Крепёж и метизы', 'Саморезы, болты, гайки, анкеры'),
        ('soputstvuyushchie', 'Сопутствующие товары', 'Оснастка и расходные материалы')]),
]
def icon(name):
    return icons[name]

def icon_tile(name):
    return f'<span class="icon-tile">{icon(name)}</span>'

def photo(file, alt, cls=''):
    return f'<img class="{cls}" src="/{file}" alt="{escape(alt)}" loading="lazy" decoding="async">'

def button(text, url='#request', cls='cta'):
    return f'<a class="{cls}" href="{escape(url, quote=True)}">{text}</a>'

def band(content, cls=''):
    return f'<section class="section {cls}"><div class="wrap">{content}</div></section>'

def headline(title, text=''):
    return f'<div class="section-head"><h2>{title}</h2>{f"<p>{text}</p>" if text else ""}</div>'

def breadcrumb(label, parent=None):
    sep = '<span class="crumb-separator" aria-hidden="true"></span>'
    middle = f'<a href="/materials/">Материалы</a>{sep}' if parent else ''
    return f'<nav class="wrap crumb" aria-label="Хлебные крошки"><a href="/">Главная</a>{sep}{middle}<span aria-current="page">{escape(label)}</span></nav>'

def inner_hero(key, title, lead, file, alt, action='Обсудить поставку'):
    crumb = breadcrumb(pages[key][3])
    hero_img = f'<img class="hero-cutout" src="/{file}" alt="{escape(alt)}" fetchpriority="high" decoding="async" width="1100" height="733">'
    action_html = (f'<div class="contact-hero-actions"><a class="cta" href="tel:{phone}">{icon("Phone")} 8 (929) 819-22-22</a><a class="sub" href="mailto:{email}">{icon("Mail")} {email}</a>{request_button("Отправить заявку","","contact-hero-request")}</div>' if key == 'contact' else button(action))
    return crumb + band(f'<div class="inner-hero"><div class="inner-copy"><h1>{title}</h1><p>{lead}</p>{action_html}</div><div class="inner-visual">{hero_img}</div></div>', 'inner-band')

def request_button(text='Запросить расчёт', category='', cls='cta'):
    return f'<a class="{cls}" href="#request" data-request="{escape(category,quote=True)}" aria-haspopup="dialog">{text}</a>'

def request_form(prefix, category=''):
    return f'''<form class="request-form" id="{prefix}-form">
    <input type="hidden" name="category" id="{prefix}-category" value="{escape(category,quote=True)}">
    <div class="request-fields">
      <label>Имя<input name="name" autocomplete="name" placeholder="Как к вам обращаться" required maxlength="100"></label>
      <label>Телефон<input name="phone" type="tel" autocomplete="tel" placeholder="+7 (___) ___-__-__" required maxlength="40"></label>
    </div>
    <label class="file-label">{icon("Paperclip")}<span><strong>Прикрепить смету или спецификацию</strong><small>PDF, Excel, Word</small></span><input type="file" name="estimate" accept=".pdf,.xlsx,.xls,.doc,.docx,.csv,.txt,.jpg,.jpeg,.png" aria-label="Выбрать смету"></label>
    <p class="file-name" data-file-name aria-live="polite" hidden></p>
    <label class="comment-field"><span class="field-label">Комментарий <span class="optional">необязательно</span></span><textarea name="comment" rows="3" maxlength="1600" placeholder="Материалы, объём, город или адрес объекта"></textarea></label>
    <div class="consent-row"><input id="{prefix}-consent" type="checkbox" name="personal_consent" value="yes" required><label for="{prefix}-consent">Я даю <a href="/consent/" target="_blank" rel="noopener noreferrer">согласие на обработку персональных данных</a>.</label></div>
    <button class="cta orange request-submit" type="submit">Подготовить заявку</button>
    <p class="form-feedback" data-form-feedback role="status" hidden></p>
    </form>'''

def direct_contacts(inline=False):
    phone_label = '<span>Позвонить<small>8 (929) 819-22-22</small></span>' if inline else '<span>Позвонить</span>'
    mail_label = f'<span>Почта<small>{email}</small></span>' if inline else '<span>Почта</span>'
    return f'''<div class="direct-grid">
      <a href="tel:{phone}">{icon("Phone")}{phone_label}</a>
      <a href="mailto:{email}">{icon("Mail")}{mail_label}</a>

    </div>'''

def contact(category=''):
    return band(f'''<div class="inline-request" id="request">
    <div class="inline-intro"><h2>Рассчитаем поставку для вашего объекта</h2><p>Передайте список материалов или смету. Уточним наличие, стоимость и условия доставки.</p></div>
    <div class="inline-form">{request_form('inline-request',category)}</div>
    <div class="inline-direct"><h3>Или свяжитесь напрямую</h3>{direct_contacts(True)}</div>
    </div>''','contact-band')

def request_dialog():
    return f'''<dialog class="request-dialog" id="request-dialog" aria-labelledby="request-title">
    <div class="request-dialog-inner">
    <button class="dialog-close" type="button" aria-label="Закрыть">{icon("X")}</button>
    <h2 id="request-title">Запросить расчёт</h2>
    <p class="dialog-intro">Оставьте контакт и коротко опишите, что нужно поставить.</p><div class="dialog-response">{icon("Clock3")} <span>Свяжемся с вами за <strong>15–30 минут</strong></span></div>
    {request_form('request')}
    <div class="dialog-direct"><h3>Или свяжитесь напрямую</h3>{direct_contacts()}</div></div></dialog>'''

def facts():
    cards = [
        ('Boxes', '12 направлений', 'Стройматериалы и оборудование в одной заявке.'),
        ('ClipboardList', 'Один расчёт', 'Перечень позиций, количество и согласованная стоимость.'),
        ('FileSearch', 'Подбор замен', 'Согласуем альтернативы по требованиям проекта до заказа.'),
        ('Truck', 'Свой транспорт', 'Организуем доставку к согласованным этапам работ.'),
    ]
    content = ''.join(f'<div><div class="fact-icon">{icon(sym)}</div><strong>{title}</strong><span>{copy}</span></div>' for sym,title,copy in cards)
    return band(f'<div class="facts">{content}</div>', 'facts-band')

catalog_details = {
    'smesi':'Тип основания, назначение помещения и фасовка.',
    'plitka':'Коллекция, формат, поверхность и артикул.',
    'pokrytiya':'Тип покрытия, цвет и требования к применению.',
    'krovlya':'Профиль, длина, цвет и перечень доборных элементов.',
    'okna':'Габариты, конфигурация, требования к профилю и стеклопакету.',
    'elektrika':'Марка, сечение, количество и параметры по проекту.',
    'slabotochka':'Тип системы, артикулы и состав комплектации.',
    'generatory':'Мощность, тип питания и требования к оборудованию.',
    'santehnika':'Размер, подключение, артикул и совместимые комплектующие.',
    'instrument':'Тип работ и совместимость с оснасткой.',
    'krepezh':'Размеры, материал, покрытие и требования проекта.',
    'soputstvuyushchie':'Совместимость и количество расходников.',
}
def product_list(items, ids=False):
    return ''.join(f'<div class="product-line" {f"id={escape(anchor)}" if ids else ""}><strong>{title}</strong><span>{examples}</span>{f"<small>Для расчёта: {catalog_details[anchor]}</small>" if ids else ""}</div>' for anchor,title,examples in items)

def assortment():
    cards = ''.join(f'<a class="catalog-card catalog-card-{i}" href="/materials/#{items[0][0]}"><div class="catalog-card-photo">{photo(file,title)}</div><div class="catalog-card-copy"><h3>{title}</h3><ul>{{items_html}}</ul><span class="catalog-card-action">Подробнее {icon("ArrowRight")}</span></div></a>'.replace('{items_html}', ''.join(f'<li>{item[1]}</li>' for item in items)) for i,(title,file,items) in enumerate(groups))
    return band('<div id="materials">'+headline('Что поставляем','Строительные материалы и оборудование — по отдельным направлениям или в одной заявке.')+f'<div class="catalog-mosaic">{cards}</div><div class="catalog-bottom"><p>Нужны конкретные марки или позиции из разных групп?</p>{button("Подобрать материалы","#quick-calc","cta orange")}{button("Весь ассортимент","/materials/","text-link")}</div></div>', 'assortment')

def split_feature(title, lead, file, alt, items, href=None, link='', reverse=False, dark=False, section_id=''):
    entries = ''.join(f'<div class="feature-item">{icon_tile(symbol)}<div><h3>{heading}</h3><p>{body}</p></div></div>' for symbol,heading,body in items)
    cta = button(link, href, 'text-link') if href else ''
    return band(f'<div class="feature-layout {"reverse" if reverse else ""}" {f"id={section_id}" if section_id else ""}>{photo({"truck.webp":"hero-delivery.png","supply-dispatch.webp":"hero-supply.png"}.get(file,file),alt,"feature-cutout")}<div class="feature-copy"><h2>{title}</h2><p>{lead}</p>{entries}{cta}</div></div>', 'feature-band')

def benefits():
    cards = [
        ('Boxes', 'Все материалы одной заявкой', 'Собираем позиции разных товарных групп в одно предложение. Не нужно отдельно запрашивать цены у нескольких поставщиков.'),
        ('MessageSquareText', 'Один контакт на всю закупку', 'Подбираем материалы, проверяем наличие и согласуем замены. По всем вопросам вы общаетесь с одним поставщиком.'),
        ('Truck', 'Доставка своим транспортом', 'Комплектуем заказ и привозим на объект к согласованной дате. Не нужно отдельно искать перевозчика.'),
    ]
    items = ''.join(f'<article><div class="benefit-icon">{icon(sym)}</div><h3>{title}</h3><p>{copy}</p></article>' for sym,title,copy in cards)
    return band(headline('Закупка через одного поставщика экономит время снабжения')+f'<div class="benefit-grid">{items}</div>', 'benefits')

steps = [
    ('ClipboardList','Заявка','Передаёте перечень и объём материалов.'),
    ('FileSearch','Подбор','Проверяем позиции, уточняем доступность и варианты.'),
    ('FileCheck2','Расчёт','Согласуем стоимость, состав и график поставки.'),
    ('PackageCheck','Комплектация','Готовим согласованный заказ к отгрузке.'),
    ('Truck','Доставка','Привозим заказ собственным транспортом.'),
]
def process():
    cards = ''.join(f'<article><div class="step-node">{icon(sym)}</div><h3>{title}</h3><p>{copy}</p></article>' for sym,title,copy in steps)
    return band(headline('От вашей сметы до материалов на объекте')+f'<div class="steps">{cards}</div>', 'process')

def conditions():
    items = [
        ('FileText','Стоимость','Сверяем цены и количество позиций, учитываем согласованную доставку.'),
        ('CalendarDays','Сроки','Уточняем готовность материалов и график рейсов.'),
        ('FileCheck2','Оплата и документы','Согласуем порядок расчёта и комплект документов до заказа.'),
    ]
    content = ''.join(f'<article class="condition-item">{icon_tile(sym)}<div><h3>{title}</h3><p>{copy}</p></div></article>' for sym,title,copy in items)
    return band(f'<div class="condition-editorial"><div class="condition-intro"><h2>До заказа согласуем условия поставки</h2><p>Чтобы сравнить предложения, важно знать не только цену материала, но и итоговую стоимость поставки на объект.</p>{request_button("Получить предложение")}</div>{photo("hero-conditions.png","Предметная иллюстрация образцов и проектной документации","condition-photo")}<div class="condition-list">{content}</div></div>', 'conditions-band')

def faq(items, title='Частые вопросы'):
    blocks = ''.join(f'<details class="faq-card"><summary><span>{question}</span><span class="faq-toggle">{icon("Plus")}</span></summary><p>{answer}</p></details>' for question,answer in items)
    return band(f'<div class="faq-layout faq-editorial"><div class="faq-intro"><h2>{title}</h2><p>Остались вопросы по вашему объекту? Обсудим напрямую.</p><a class="text-link" href="tel:{phone}">{icon("Phone")} Позвонить</a></div><div class="faq-list">{blocks}</div></div>','faq-band')

common_questions = [
    ('Когда ответите на заявку?', 'Свяжемся с вами за 15–30 минут. Срок подготовки расчёта зависит от состава спецификации, наличия и условий доставки.'),
    ('Можно запросить расчёт для сравнения с другим поставщиком?', 'Да. Пришлите перечень материалов или часть сметы. Сверим позиции и предложим условия поставки по вашей задаче.'),
    ('Можно объединить разные материалы в одной заявке?', 'Да. Пришлите общий список: отделочные и инженерные материалы, крепёж, инструмент и другие позиции. Проверим возможность поставки по каждому наименованию.'),
    ('Можно заказать только часть сметы?', 'Да. Передайте перечень на один этап строительства или отдельную товарную группу. Необязательно передавать всю закупку объекта.'),
    ('Что делать, если нужна конкретная марка?', 'Укажите производителя и артикул. Проверим доступность. Если потребуется аналог, согласуем его с вами до закупки.'),
    ('Как узнать цену и срок поставки?', 'Пришлите список или спецификацию, количество, адрес объекта и нужную дату. Рассчитаем доступные позиции и уточним условия доставки.'),
    ('Можно доставлять материалы несколькими партиями?', 'Да, обсудим состав каждой партии и даты по вашему графику работ. Возможность и стоимость каждого рейса согласуем заранее.'),
    ('Куда доставляете материалы?', 'Работаем по Ростову-на-Дону, ЛНР и ДНР. Возможность рейса и стоимость зависят от адреса, объёма и условий приёмки.'),
    ('Как уточнить НДС, минимальную партию и условия оплаты?', 'Укажите требования вашей организации и объём закупки. Уточним применимые условия, порядок оплаты и комплект документов до заказа.'),
]
delivery_items = [
    ('Truck','Собственные грузовые машины','Организуем транспорт с учётом объёма заказа.'),
    ('MapPin','Ростов-на-Дону, ЛНР и ДНР','Возможность и стоимость рейса согласуем по адресу.'),
    ('CalendarDays','Поставки по этапам','Обсудим несколько отгрузок, если материалы нужны к разным датам.'),
]
supply_items = [
    ('Boxes','Комплектация','Объединяем позиции разных товарных групп в общей закупке.'),
    ('FileSearch','Подбор по проекту','Сверяем марки, количество и требования спецификации.'),
    ('ListChecks','Согласование','Обсуждаем стоимость, замены и сроки до заказа.'),
]
home_hero = (root/'hero.html').read_text()

def practical_panel(title, lead, rows, action='', href='#request', cls=''):
    entries=''.join(f'<div class="practical-row">{icon_tile(sym)}<div><h3>{heading}</h3><p>{copy}</p></div></div>' for sym,heading,copy in rows)
    return band(f'<div class="practical-panel {cls}"><div class="practical-intro"><h2>{title}</h2><p>{lead}</p>{button(action,href) if action else ""}</div><div class="practical-rows">{entries}</div></div>')

def format_cards(title, entries):
    return band(headline(title)+'<div class="format-grid">'+''.join(f'<article>{photo(file,alt)}<div><h3>{heading}</h3><p>{copy}</p><ul>{items}</ul>{request_button(action,heading,"text-link")}</div></article>' for file,alt,heading,copy,items,action in entries)+'</div>')

def market_evidence():
    return band(f"""<div class="market-evidence">
    <div class="market-heading"><h2>Закупки проще, когда за поставку отвечает один поставщик</h2><p>Поиск поставщиков, согласования и координация поставок отнимают ресурс отдела закупок. ЮгПрофТорг берёт эти задачи на себя в пределах согласованной заявки.</p></div>
    <div class="market-proof">
      <div class="market-numbers">
      <article><span class="market-kicker">Нагрузка на закупщика</span><strong aria-label="Более 20"><span class="count-value" data-count="20" aria-hidden="true">20</span><span class="count-plus" aria-hidden="true">+</span></strong><h3>Процедур в месяц</h3><p>На одного специалиста в половине строительных компаний из исследования.</p></article>
      <article><span class="market-kicker">Сроки закрытия заявок</span><strong aria-label="От 2 до 3"><span class="market-range" aria-hidden="true">2–3</span></strong><h3>Недели на заявку</h3><p>Такой срок закрытия заявок отметили 40% опрошенных строительных компаний.</p></article>
      </div>
      <article class="market-solution"><span class="market-solution-label">{icon("Check")} Что меняет ЮгПрофТорг</span><h3>Один список. Один поставщик.</h3><div class="market-answer"><span class="market-answer-icon">{icon("ClipboardList")}</span><div><strong>Один согласованный перечень</strong><p>Объединяем разные материалы в одной спецификации и проверяем позиции за вас.</p></div></div><div class="market-answer"><span class="market-answer-icon">{icon("Truck")}</span><div><strong>Единый контакт и доставка</strong><p>Согласуем состав, замены и график в одном контакте, организуем доставку.</p></div></div>{request_button('Отправить смету','','cta')}</article>
    </div>
    <p class="market-source">Источник отраслевых данных: <a href="https://www.b2b-center.ru/news/?id=508&amp;lang=eng" target="_blank" rel="noopener noreferrer">B2B-Center, 24.06.2025</a>. Исследование 750 средних и крупных предприятий России разных отраслей (выручка от 7 млрд ₽). Это показатели отраслевой выборки, не обещание сроков ЮгПрофТорг.</p></div>""",'market-band')

def brands():
    brands=[('krenvia','KRENVIA','mix'),('formkrov','FORMKROV','roof'),('voltrix','VOLTАRIX','bolt'),('hydroviks','HYDROVIKS','pipe'),('fixterra','FIXTERRA','fix'),('mixorda','MIXORDA','tile')]
    logos=''.join(f'<div class="brand-mark {key}"><i class="brand-symbol {sym}" aria-hidden="true"></i><strong>{name}</strong></div>' for key,name,sym in brands)
    return band('<div class="section-head brand-head"><div><h2>Производители строительных материалов</h2><p class="brand-preview-caption">Макет блока брендов</p></div><div class="brand-head-side"><p>Укажите нужного производителя в заявке — проверим возможность поставки.</p><button class="brand-pause" type="button" aria-label="Приостановить движение логотипов" aria-pressed="false"><span aria-hidden="true">Ⅱ</span></button></div></div>'+f'<div class="brand-marquee" tabindex="0" aria-label="Демонстрационные логотипы производителей"><div class="brand-track"><div class="brand-set">{logos}</div><div class="brand-set" aria-hidden="true">{logos}</div></div></div>','brand-band')

def decision_compare():
    rows=[
        ('Отдельные запросы цен','Запрашивать цены и наличие у разных продавцов, сопоставлять предложения.','Один список на расчёт','Отправляете общую спецификацию. Мы проверяем доступность и рассчитываем согласованный перечень.'),
        ('Повторные согласования','При изменениях в смете снова обращаться к отдельным поставщикам.','Замены в общей заявке','Уточняем изменения и предлагаем варианты на согласование до закупки.'),
        ('Координация перевозок','Самостоятельно согласовывать готовность заказов и транспорт.','Своя логистика','Комплектуем согласованную партию и планируем рейс собственным транспортом.'),
        ('Несколько контактов','Вести переписку и уточнять статус у разных контрагентов.','Один контакт по поставке','Обсуждаете состав заказа и график с ЮгПрофТорг.'),
    ]
    cards = []
    for side,title,mark in [(0,'Закупки у разных поставщиков','X'),(1,'С ЮгПрофТорг','Check')]:
        lines = ''.join(f'<div class="compare-task"><span class="compare-mark">{icon(mark)}</span><div><strong>{row[side*2]}</strong><p>{row[side*2+1]}</p></div></div>' for row in rows)
        cards.append(f'<article class="compare-card compare-{side+1}"><h3>{title}</h3>{lines}</article>')
    return band(headline('Меньше отдельных закупок — проще контролировать поставку','Передайте нам работу с перечнем материалов, сохранив контроль над составом, ценой и сроками.')+f'<div class="compare-cards">{"".join(cards)}</div>','comparison-band')

def supply_example():
    goods=[
        ('g0.webp','Отделочные материалы','Смеси, плитка, покрытия'),
        ('g2.webp','Инженерные системы','Кабель, сантехника, комплектующие'),
        ('drill.webp','Монтаж','Крепёж, оснастка и инструмент'),
    ]
    tiles=''.join(f'<div class="bundle-item">{photo(file,title)}<div><strong>{title}</strong><span>{desc}</span></div></div>' for file,title,desc in goods)
    return band(f'<div class="work-example bundle-example"><div class="work-copy"><h2>Разные материалы — одна заявка</h2><p>Не нужно отправлять отдельный запрос на каждый вид работ. Объедините всё, что требуется объекту, в одном списке или приложите готовую смету.</p>{request_button("Рассчитать свой перечень","Комплексная закупка","cta orange")}</div><div class="bundle-visual"><div class="bundle-inputs">{tiles}</div><div class="bundle-connector" aria-hidden="true"><span></span><i></i></div><div class="bundle-output">{icon("ClipboardList")}<div><strong>Одна заявка на расчёт</strong><span>Проверим наличие, согласуем состав, стоимость и поставку.</span></div></div></div></div>','example-band')

def material_sets(home=False):
    choices = ''.join(f'<label class="picker-choice"><input type="checkbox" name="direction" value="{escape(title,quote=True)}"><span>{photo(file,"")}<strong>{title}</strong>{icon("Check")}</span></label>' for title,file,_ in groups)
    n = 2 if home else 1
    progress = ('<span data-progress="1" aria-current="step"><b>1</b> Задача</span><i></i>' if home else '')
    current = '' if home else ' aria-current="step"'
    progress += f'<span data-progress="{n}"{current}><b>{n}</b> Материалы</span><i></i><span data-progress="{n+1}"><b>{n+1}</b> Контакт</span>'
    tasks = [('Комплектация объекта','Building2','Разные группы по общей смете'),('Разовая закупка','Boxes','Материалы для конкретного вида работ'),('Поставка по этапам','CalendarDays','Несколько партий по графику'),('Расчёт готовой сметы','FileSpreadsheet','Есть ведомость или перечень')]
    task_options = ''.join(f'<label class="picker-task"><input type="radio" name="task" value="{title}"><span>{icon_tile(sym)}<strong>{title}</strong><small>{desc}</small>{icon("Check")}</span></label>' for title,sym,desc in tasks)
    task_step = f'<div data-picker-step="1" class="picker-step"><h3 tabindex="-1">Какую задачу нужно решить?</h3><div class="picker-task-grid">{task_options}</div><button type="button" class="cta picker-next" data-next="task">Продолжить {icon("ArrowRight")}</button><a class="picker-skip" href="#request" data-request="Расчёт готовой сметы">{icon("Paperclip")} Уже есть смета? Отправить без подбора</a></div>' if home else ''
    step_hidden = ' hidden' if home else ''
    back = '<button type="button" class="picker-back">Назад</button>' if home else ''
    title = 'Соберите заявку под ваш объект' if home else 'Подберём материалы под вашу задачу'
    return band(f"""<div class="quick-calc picker {'home-picker' if home else ''}" id="quick-calc">
      <div class="calc-intro"><h2>{title}</h2><p>Выберите нужные направления, укажите, что требуется объекту. Проверим позиции и подготовим предложение с учётом доставки.</p><div class="calc-art">{photo('hero-materials.png','Предметная иллюстрация материалов')}</div><div class="picker-outcome">{icon_tile("ClipboardList")}<div><strong>Что будет в расчёте</strong><small>Позиции, количество, цены и условия доставки</small></div></div></div>
      <form class="calc-form request-form picker-form" id="quick-calc-form">
        <input type="hidden" name="category" value="Подбор материалов"><input type="hidden" name="comment">
        <div class="picker-progress" aria-label="Шаги подбора">{progress}</div>
        {task_step}
        <div data-picker-step="{n}" class="picker-step"{step_hidden}>
          <h3 tabindex="-1">Что нужно поставить?</h3><p class="picker-hint">Можно выбрать несколько направлений</p>
          <div class="picker-options">{choices}</div>
          <label class="picker-details" data-task-detail hidden><span data-task-label></span> <span class="optional">необязательно</span><input name="task_detail" maxlength="180" disabled></label>
          <label class="picker-details">Позиции и количество <span class="optional">необязательно</span><textarea name="materials_text" rows="2" maxlength="900" placeholder="Например, плиточный клей — 500 кг, плитка — 80 м²"></textarea></label>
          <div class="picker-actions materials-actions">{back}<button type="button" class="cta picker-next" data-next="materials">Далее {icon("ArrowRight")}</button></div>
        </div>
        <div data-picker-step="{n+1}" class="picker-step" hidden>
          <h3 tabindex="-1">Куда доставить материалы?</h3>
          <div class="picker-summary" id="picker-summary" aria-live="polite"></div>
          <label>Город или адрес объекта<input name="city" required maxlength="120" placeholder="Например, Ростов-на-Дону"></label>
          <div class="request-fields"><label>Имя<input name="name" autocomplete="name" required maxlength="100" placeholder="Как к вам обращаться"></label><label>Телефон<input name="phone" type="tel" autocomplete="tel" required maxlength="40" placeholder="+7 (___) ___-__-__"></label></div>
          <label class="file-label">{icon("Paperclip")}<span><strong>Прикрепить смету</strong><small>PDF, Excel, Word — необязательно</small></span><input type="file" name="estimate" accept=".pdf,.xlsx,.xls,.doc,.docx,.csv,.txt,.jpg,.jpeg,.png" aria-label="Выбрать смету"></label><p class="file-name" data-file-name aria-live="polite" hidden></p>
          <div class="consent-row"><input id="picker-consent" type="checkbox" name="personal_consent" value="yes" required><label for="picker-consent">Я даю <a href="/consent/" target="_blank" rel="noopener noreferrer">согласие на обработку персональных данных</a>.</label></div>
          <div class="picker-actions"><button type="button" class="picker-back">Назад</button><button type="submit" class="cta calc-submit">Получить предложение {icon("ArrowRight")}</button></div>
          <p class="picker-response">{icon("Clock3")} Свяжемся за 15–30 минут после получения заявки.</p><p class="form-feedback" data-form-feedback role="status" hidden></p>
        </div>
        <p class="picker-error" role="status" hidden></p>
        <noscript>Для подбора включите JavaScript или свяжитесь с нами по телефону.</noscript>
      </form>
    </div>""",'calc-band')

def delivery_schedule():
    stages = [
        ('roof-window.webp','Материалы для кровли и остекления','Закрытие контура','Кровля и окна к готовности зоны монтажа.'),
        ('g2.webp','Инженерные материалы','Инженерные работы','Электрика и сантехника по готовности помещений.'),
        ('g0.webp','Отделочные материалы','Чистовая отделка','Смеси, плитка и покрытия под начало отделочных работ.'),
    ]
    cards = ''.join(f'<article class="shipment-stage">{photo(file,alt)}<div class="shipment-copy"><div class="shipment-label"><span>Этап {i+1}</span><div aria-hidden="true"></div></div><h3>{title}</h3><p>{body}</p></div></article>' for i,(file,alt,title,body) in enumerate(stages))
    return band(f'<div class="shipment-plan">{headline("Поставки по графику строительства","Пример последовательности. Состав партий и даты согласуем с учётом вашего объекта.")}<div class="shipment-grid">{cards}</div><div class="shipment-action"><div>{icon_tile("CalendarDays")}<p><strong>Согласуем график до отгрузки</strong><span>Передайте желаемые даты — обсудим состав и стоимость каждой партии.</span></p></div>{request_button("Запланировать поставку","Поэтапная доставка","cta orange")}</div></div>','shipment-band')

def delivery_receipt():
    items=[('CalendarDays','До отгрузки','Согласуем дату, адрес, доступ транспорта и способ разгрузки. Уточните, нужен ли пропуск, ограничения по высоте или времени.'),('Truck','На площадке','Ответственный за приёмку должен быть на связи. Заранее обсудим, где поставить машину и кто обеспечит разгрузку.'),('ListChecks','При получении','Сверьте маркировку, количество и видимое состояние упаковки с документами. При расхождениях сообщите нам и согласуйте дальнейшие действия.')]
    return band(headline('Как подготовиться к приёмке груза')+'<div class="receipt-flow">'+''.join(f'<article><div class="receipt-symbol">{icon(sym)}</div><h3>{title}</h3><p>{copy}</p></article>' for sym,title,copy in items)+'</div>','soft-band')

def about_scope():
    return band("""<div class="scope-layout">"""+photo('hero-supply.png','Предметная иллюстрация строительных материалов','feature-cutout')+"""<div class="scope-copy"><h2>Ведём поставку от запроса до приёмки на объекте</h2><p>ЮгПрофТорг специализируется на снабжении, а не на строительных работах. Наш формат позволяет передавать одному контрагенту разноплановые заявки.</p><div class="scope-facts"><div><strong>12</strong><span>товарных направлений</span></div><div><strong>1</strong><span>точка контакта по закупке</span></div></div><div class="scope-transport">"""+icon_tile('Truck')+"""<div><strong>Собственная грузовая логистика</strong><p>Комплектация и доставка согласованного заказа.</p></div></div>"""+button('Узнать о снабжении','/snabzhenie/','text-link')+"""</div></div>""")

def first_order():
    return band(headline('Начните с одной закупки','Чтобы оценить, подходит ли ЮгПрофТорг вашему объекту, не нужно сразу передавать все снабжение.')+"""<div class="first-order"><div><h3>Что можно проверить при первом обращении</h3><ul><li>Можем ли закрыть ваш список или отдельный раздел.</li><li>Как устроен подбор и согласование изменений.</li><li>Как предложенная цена и сроки соотносятся с вашими условиями.</li><li>Какие документы и условия расчёта доступны для вашей организации.</li></ul></div><div><h3>Отправьте текущую заявку</h3><p>Начните с реальной потребности объекта. Это позволит сравнить предложение без абстрактных обещаний.</p>"""+request_button('Отправить список','','cta orange')+"""</div></div>""",'soft-band')

def quote_evidence():
    example = f"""<div class="quote-compare">
        <h3>Сравним предложения по одной базе</h3>
        <div class="quote-metric"><div>{icon_tile("Boxes")}<strong>Материалы</strong></div><span>+</span><div>{icon_tile("Truck")}<strong>Доставка</strong></div></div>
        <div class="quote-total"><span>Итог закупки на объект</span>{icon("Check")}</div>
        <div class="quote-checks">
          <div>{icon("Check")}<div><strong>Одинаковые единицы</strong><p>Например, на 500 кг нужны 20 мешков по 25 кг или 25 мешков по 20 кг. Сравниваем цену всего объёма.</p></div></div>
          <div>{icon("Check")}<div><strong>Одинаковая комплектность</strong><p>Проверяем, входят ли нужные комплектующие и согласованы ли замены.</p></div></div>
          <div>{icon("Check")}<div><strong>Одинаковые условия отгрузки</strong><p>Учитываем адрес, партии и сроки, чтобы сравнить стоимость с доставкой.</p></div></div>
        </div>
    </div>"""
    return band(f"""<div class="quote-evidence"><div class="quote-copy"><h2>Уже есть предложение от поставщика?</h2><p>Пришлите свою смету или перечень позиций на альтернативный расчёт. Сравните состав заказа, стоимость с доставкой, варианты замен и условия поставки.</p><div class="quote-links"><a href="/zayavka.xlsx" class="quote-file">{icon_tile("FileSpreadsheet")}<span><strong>Бланк заявки</strong><small>Excel · заполните свой список</small></span>{icon("Download")}</a><a href="/yugproftorg.pdf" class="quote-file">{icon_tile("FileText")}<span><strong>Презентация компании</strong><small>PDF · направления поставки</small></span>{icon("ArrowRight")}</a></div>{request_button("Запросить альтернативный расчёт","Альтернативный расчёт","cta orange")}<p class="quote-low-risk">Можно начать с одной партии или отдельного раздела сметы.</p></div><div class="quote-sheet">{example}</div></div>""", 'quote-band')

def home_contact():
    return band(f"""<div class="home-contact" id="request"><div class="home-contact-copy"><h2>Рассчитаем поставку на ваш объект</h2><p>Пришлите смету, спецификацию или список материалов. Уточним потребность и подготовим предложение с учётом доставки.</p><div class="closing-response">{icon("Clock3")}<span><strong>15–30 минут</strong> — время ответа на обращение</span></div>{request_button('Отправить смету '+icon('Paperclip'),'Расчёт готовой сметы','cta orange')}<a class="home-phone" href="tel:{phone}">{icon("Phone")}<span><small>Обсудить закупку по телефону</small>8 (929) 819-22-22</span></a></div><div class="home-contact-art">{photo('hero-contact.png','Предметная иллюстрация телефона и документации')}</div><div class="home-contact-mail"><a href="mailto:{email}">{icon("Mail")} {email}</a><a href="/kontakty/">Все контакты {icon("ArrowRight")}</a></div></div>""",'contact-band')

main_home = home_hero + facts() + assortment() + material_sets(home=True) + market_evidence() + quote_evidence() + split_feature('Доставим материалы прямо на стройку','Согласуем рейс с готовностью заказа и вашим графиком работ.','truck.webp','Иллюстрация грузовой доставки на стройку',delivery_items,'/dostavka/','Подробнее о доставке',reverse=True) + faq(common_questions) + home_contact()

main_supply = inner_hero('supply','Комплексное снабжение строительных объектов','От закупки материалов на отдельный вид работ до поставок по графику строительства. Работаем по вашей спецификации: подбираем, комплектуем и привозим заказ.','hero-supply.png','Предметная иллюстрация комплекта строительных материалов','Отправить спецификацию')
main_supply += decision_compare()
main_supply += format_cards('Какой формат снабжения вам нужен?',[
    ('samples.webp','Материалы и спецификация','Разовая закупка','Когда нужен определённый объём материалов для объекта или этапа работ.','<li>Одна ведомость на расчёт</li><li>Согласование состава, цены и доставки</li><li>Поставка согласованной партии</li>','Рассчитать закупку'),
    ('m5.webp','Комплектация материалов','Поставки по этапам строительства','Когда закупки повторяются и материалы нужны к разным датам.','<li>Обсуждаем потребность по этапам</li><li>Согласуем состав и даты партий</li><li>Уточняем изменения по мере работ</li>','Обсудить график')])
main_supply += quote_evidence()
main_supply += practical_panel('Что вы получаете до закупки','Коммерческое предложение, по которому можно сверить заказ с вашей сметой и принять решение.',[
    ('ListChecks','Состав заказа','Наименования и количество доступных позиций. Если какой-то позиции нет, обсуждаем альтернативу отдельно.'),
    ('FileText','Цена материалов и доставка','Согласуем цену на комплект и стоимость рейса, чтобы можно было сравнить общую сумму закупки.'),
    ('CalendarDays','Сроки и график','Уточняем доступность материалов и возможные даты поставки до согласования заказа.')],'Получить предложение',cls='practical-contrast')
main_supply += split_feature('Вы контролируете состав заказа, мы организуем закупку','Не нужно передавать нам управление стройкой. Вы задаёте требования проекта, а мы работаем с перечнем материалов.','supply-dispatch.webp','Иллюстрация комплектации материалов',[
    ('FileSearch','Подбираем позиции','По маркам, артикулам или характеристикам из вашей ведомости.'),
    ('ListChecks','Согласуем отклонения','Если требуется замена, показываем вариант и согласуем его с вами до закупки.'),
    ('Truck','Организуем поставку','Комплектуем заказ и согласуем рейсы с ответственным за приёмку.')],'/materials/','Посмотреть ассортимент',reverse=True)
main_supply += faq([('Можно передать только часть закупок?','Да, отправьте перечень нужных материалов. Необязательно передавать снабжение всего объекта.'),('Что делать, если смета меняется?','Передайте актуализированный перечень. Уточним изменения, доступность и стоимость до согласования следующей партии.'),('Можно ли использовать конкретные марки из проекта?','Да. Укажите производителя, артикул и характеристики. Возможность поставки проверим по заявке.'),('Какие условия оплаты?','Оплату, документы и прочие условия сделки согласуем в предложении до заказа.'),('Как согласовать несколько поставок?','Укажите приоритетные материалы и желаемые даты. Обсудим состав каждой партии и рейс.')])+contact()
# All twelve product directions remain visible; supporting specs can be expanded.
catalog = ''
for i,(title,file,items) in enumerate(groups):
    visible_items = ''.join(f'<li id="{anchor}">{name}</li>' for anchor,name,_ in items)
    details = ''.join(f'<div class="compact-product"><strong>{name}</strong><p>{examples}. {catalog_details[anchor]}</p></div>' for anchor,name,examples in items)
    detail = next((data for data in category_pages.values() if data['task'] == title), None)
    if i == 2: detail = category_pages['electrical']
    if i == 3: detail = category_pages['plumbing']
    if i == 4: detail = category_pages['fasteners']
    more = f'<a class="category-text-link" href="{detail["url"]}">{detail["name"]} {icon("ArrowRight")}</a>' if detail else ''
    catalog += f'<article class="compact-catalog-card" id="group-{i}"><div class="compact-catalog-image">{photo(file,title)}</div><div class="compact-catalog-copy"><h3>{title}</h3><ul>{visible_items}</ul><details class="catalog-spec"><summary>Примеры и параметры {icon("ChevronDown")}</summary>{details}</details>{more}<a class="catalog-card-action" href="#quick-calc" data-calc-material="{escape(title,quote=True)}">Рассчитать {icon("ArrowRight")}</a></div></article>'

main_materials = inner_hero('materials','Строительные материалы и оборудование','От отделки и инженерных систем до инструмента и крепежа. Поставляем материалы по спецификации, проверяем нужные марки и подбираем варианты под требования проекта.','hero-materials.png','Предметная иллюстрация ассортимента стройматериалов и оборудования','Запросить расчёт')
main_materials += band(headline('Ассортимент','12 товарных направлений. Укажите нужные позиции, артикулы и количество — проверим возможность поставки.')+'<div class="compact-catalog" id="materials">'+catalog+'</div>', 'catalog-band')
main_materials += material_sets()
main_materials += split_feature('Нужна точная марка или допустим аналог?','При подборе важно сохранить требования проекта, а не только найти товар с похожим названием.','supply-dispatch.webp','Иллюстрация комплектации заказа',[
    ('FileSearch','Товар по артикулу','Проверяем возможность поставки конкретной марки и модели.'),
    ('ListChecks','Подбор по характеристикам','Если марка не указана, потребуется назначение, размер или другие параметры из проекта.'),
    ('Boxes','Комплектующие и расходники','Учитываем позиции, указанные в спецификации; недостающие детали уточняем при подборе.')],'/snabzhenie/','Как работает комплексное снабжение',dark=True)
main_materials += band(f"""<div class="calculation-guide">
    {headline("Что указать для точного расчёта","Если есть готовая смета — приложите её, заполнять список вручную не нужно.")}
    <div class="calculation-guide-grid">
        <article>{icon_tile("FileText")}<h3>Наименование и параметры</h3><p>Марка, артикул или требования проекта: формат плитки, тип кабеля, мощность оборудования.</p></article>
        <article>{icon_tile("Boxes")}<h3>Количество и единицы</h3><p>Штуки, метры, упаковки, килограммы или другие единицы из ведомости.</p></article>
        <article>{icon_tile("CalendarDays")}<h3>Куда и когда доставить</h3><p>Адрес объекта и желаемая дата; отдельно укажите, если нужны разные партии.</p></article>
    </div>
    <div class="calculation-guide-action"><p>Отправьте ведомость — уточним детали и подготовим расчёт.</p>{request_button("Приложить спецификацию","Расчёт готовой сметы","cta")}</div>
    </div>""", "calculation-guide-band")
main_materials += faq([('Что делать, если нужной позиции нет в списке?','Пришлите марку или описание. Проверим возможность поставки — перечень на странице не является полным складским каталогом.'),('Есть ли фиксированный прайс-лист?','Цена зависит от конкретных позиций, количества и условий. Сравнивайте предложения с учётом цены за одинаковую единицу, комплектности и доставки до объекта.'),('Можно ли заказать продукцию разных производителей?','Да, пришлите общий список. Проверим доступность каждой марки и согласуем состав.'),('Обязательно ли иметь артикулы?','Нет. Пришлите характеристики, проектную спецификацию или понятное описание. Недостающие параметры уточним.'),('Можно ли заказать только одну товарную группу?','Да, не требуется комплектовать весь объект. Возможность поставки и условия уточним по вашему объёму.')])+contact()

main_delivery = inner_hero('delivery','Доставка строительных материалов на объект','Доставляем заказ собственным грузовым транспортом. Согласуем состав рейса, стоимость и условия приёмки до отгрузки.','hero-delivery.png','Иллюстрация грузового транспорта с комплектом материалов','Уточнить доставку')
main_delivery += band('<div class="delivery-regions"><div><h2>Куда доставляем</h2><p>Для расчёта сообщите точный адрес объекта: возможность рейса и стоимость зависят от маршрута и груза.</p></div><div>'+''.join(f'<div>{icon_tile("MapPin")}<strong>{region}</strong></div>' for region in ['Ростов-на-Дону','ЛНР','ДНР'])+'</div></div>')
main_delivery += format_cards('Доставить всё сразу или по графику?',[
    ('truck.webp','Грузовой транспорт','Одна партия','Когда площадка готова принять весь согласованный объём.','<li>Один согласованный перечень груза</li><li>Уточняем дату и условия приёмки</li>','Уточнить рейс'),
    ('g5.webp','Материалы на строительной площадке','Несколько партий','Когда материалы нужны по мере выполнения работ или негде разместить весь объём.','<li>Обсуждаем состав каждой партии</li><li>Согласуем очередность и стоимость рейсов</li>','Обсудить график доставки')])
main_delivery += delivery_schedule()
main_delivery += practical_panel('Что нужно сообщить для расчёта доставки','Эти детали помогают заранее подобрать вариант рейса и избежать сюрпризов на площадке.',[
    ('MapPin','Адрес и подъезд','Точка въезда, режим доступа, пропуск, ограничения по габаритам машины, если они есть.'),
    ('Boxes','Состав и объём груза','Перечень материалов, количество, особые требования к перевозке.'),
    ('CalendarDays','Условия приёмки','Желаемая дата, контакт ответственного, место и порядок разгрузки.')],'Уточнить стоимость',cls='practical-contrast')
main_delivery += delivery_receipt()
main_delivery += faq([('Входит ли разгрузка в стоимость?','Порядок разгрузки и необходимость техники согласуем отдельно до рейса. Не считайте услугу включённой, пока она не согласована.'),('Можно ли перенести дату?','Сообщите новую дату как можно раньше. Возможность переноса зависит от готовности заказа и транспорта.'),('Как принимать материалы?','При приёмке сверьте фактическое количество и состояние товара с согласованным перечнем. Если есть расхождения, сообщите поставщику.'),('Как узнать стоимость доставки?','Назовите адрес и объём. Стоимость рейса согласуем до отгрузки.')])+contact()

main_about = inner_hero('about','ЮгПрофТорг — поставщик для строительных организаций','Комплектуем закупки подрядчиков и застройщиков материалами и оборудованием. Работаем по заявке и доставляем заказы собственным транспортом.','hero-about.png','Предметная композиция из строительных материалов и проектной документации','Связаться с нами')
main_about += about_scope()
main_about += band(headline('С кем работаем')+'<div class="audience-list">'+''.join(f'<article>{icon_tile(sym)}<h3>{title}</h3><p>{copy}</p></article>' for sym,title,copy in [('Building2','Застройщики','Материалы для объекта и поставки к согласованным этапам.'),('Boxes','Генподрядчики','Комплектация разнородных групп товаров по общей спецификации.'),('ListChecks','Специализированные подрядчики','Закупки под отдельный вид работ: отделку, кровлю, инженерные системы.')])+'</div>')
main_about += practical_panel('Что можно уточнить о поставщике до заказа','При первом обращении предлагаем обсудить условия вашей закупки и запросить необходимые документы.',[
    ('FileText','Реквизиты и документы','Запросите реквизиты компании и перечень документов, необходимых для вашей закупки.'),
    ('ListChecks','Условия сделки','Согласуйте ассортимент, стоимость, порядок оплаты и условия поставки.'),
    ('Truck','Логистика и передача товара','Уточните способ доставки, место передачи заказа и ответственного за приёмку.')],'Запросить информацию',cls='practical-contrast')
main_about += band('<div class="compact-cta compact-panel"><div><h2>Презентация компании</h2><p>Направления поставки, формат работы и контактные данные.</p></div>'+button('Открыть PDF '+icon('ArrowRight'),'/yugproftorg.pdf')+'</div>')
main_about += first_order() + contact()
main_contact = inner_hero('contact','Контакты ЮгПрофТорг','Обсудите закупку с отделом снабжения или отправьте готовую спецификацию.','hero-contact.png','Иллюстрация телефона и проектной документации','Отправить заявку')+band('<div class="contact-grid"><article>'+icon_tile('Phone')+'<h2>Телефоны</h2><a href="tel:'+phone+'">8 (929) 819-22-22</a><a href="tel:+79034305999">8 (903) 430-59-99</a></article><article>'+icon_tile('Mail')+'<h2>Почта</h2><a href="mailto:'+email+'">'+email+'</a><p>Для заявки со сметой укажите объект и желаемую дату поставки.</p></article><article>'+icon_tile('MapPin')+'<h2>География</h2><p>Ростов-на-Дону, ЛНР и ДНР</p><a class="text-link" href="/dostavka/">Подробнее о доставке</a></article></div>')+band('<div class="compact-cta"><div><h2>Готовите заявку на поставку?</h2><p>В бланке можно указать наименование, количество и требования к материалам. Добавьте адрес объекта и нужную дату. Реквизиты и условия сделки запрашивайте по телефону или почте.</p></div>'+button('Скачать бланк Excel','/zayavka.xlsx')+'</div>','soft-band')+contact()

def legal_page(key, content):
    draft_note = '' if legal_approved else '<p class="legal-draft"><strong>Проект для закрытого предпросмотра.</strong> Реквизиты оператора и фактические условия обработки должны быть подтверждены до публичного запуска. Документ пока не утверждён.</p>'
    return breadcrumb(pages[key][3])+band(f'<article class="legal-document"><h1>{pages[key][3]}</h1><p class="legal-date">Редакция от {legal_version}</p>{draft_note}{content}</article>','legal-band')

privacy_content = f'''<h2>1. Общие положения</h2>
<p>Политика описывает обработку персональных данных посетителей сайта ЮгПрофТорг, обращающихся за расчётом, консультацией или поставкой материалов, с учётом Федерального закона от 27.07.2006 № 152-ФЗ «О персональных данных».</p>
<p><strong>Оператор:</strong> {operator_details}. Для обращений по вопросам персональных данных: <a href="mailto:{email}">{email}</a>.</p>
<h2>2. Цель и состав данных</h2>
<p>Цель — рассмотреть обращение, подготовить расчёт поставки, связаться с заявителем и согласовать условия возможного заказа. Обрабатываются данные, предоставленные заявителем: имя, номер телефона, адрес электронной почты отправителя, комментарий, сведения о потребности и выбранном направлении, а также сведения в приложенных к письму документах, необходимые для рассмотрения заявки.</p>
<p>Категории субъектов: физические лица, индивидуальные предприниматели и представители организаций, которые обращаются за поставкой. Не направляйте лишние сведения, специальные категории персональных данных, паспортные данные и данные других лиц без законного основания.</p>
<h2>3. Как поступают данные</h2>
<p>В текущей версии сайта поля формы используются локально в браузере для подготовки письма. Сайт не загружает выбранный файл на сервер и не сохраняет заявки в собственной базе. Пользователь самостоятельно отправляет письмо на <a href="mailto:{email}">{email}</a> и при необходимости прикрепляет к нему смету. Получатель обрабатывает данные после получения письма; при прямом обращении по телефону или почте данные предоставляются непосредственно при общении.</p>
<p>Правовое основание обработки через форму — отдельное <a href="/consent/">согласие заявителя</a>. При рассмотрении обращения, заключении или исполнении договора и выполнении обязательных требований закона могут применяться и иные основания статьи 6 закона № 152-ФЗ.</p>
<h2>4. Действия с данными, хранение и удаление</h2>
<p>Для указанных целей могут выполняться получение, запись, систематизация, хранение, уточнение, использование, ограничение доступа и уничтожение данных, с использованием средств автоматизации и без них. Предлагаемый для обращений без заключённого договора срок — до 90 дней после завершения общения, если не требуется более длительное хранение по закону. Данные, необходимые для исполнения договора или обязательного учёта, хранятся по соответствующим основаниям и срокам. После достижения цели данные подлежат удалению или уничтожению, если отсутствует законное основание для дальнейшего хранения.</p>
<h2>5. Получатели, локализация и безопасность</h2>
<p>Доступ предоставляется только уполномоченным лицам, которым данные необходимы для обработки заявки. Передача третьим лицам возможна только при наличии законного основания и в пределах цели обработки, в том числе при организации согласованной поставки. Согласие на рекламные рассылки или распространение данных настоящим документом не предоставляется.</p>
<p>Место хранения входящих писем, состав привлечённых сервисов и наличие трансграничной передачи подлежат проверке оператором до запуска. При сборе персональных данных граждан РФ должны соблюдаться требования статьи 18 закона № 152-ФЗ о локализации. Оператор должен применять организационные и технические меры защиты, ограничивать доступ и обеспечивать безопасное удаление данных. На уровне текущей версии сайта применяются HTTPS, политика ограничений загрузки ресурсов и запрет серверной отправки формы. Фактический перечень мер защиты почты, рабочих устройств и иных систем должен быть подтверждён перед утверждением политики.</p>
<h2>6. Cookies и технические сведения</h2>
<p>В коде текущей версии нет подключённых систем рекламной аналитики, установки собственных cookies или сохранения заполненных полей в локальном хранилище. Платформа размещения и доступа к сайту может использовать технические cookies и журналы запросов для авторизации, безопасности и работы сервиса. Состав и сроки хранения этих сведений необходимо уточнить у поставщика платформы. При подключении аналитики или маркетинговых cookies условия будут пересмотрены.</p>
<h2>7. Права заявителя и отзыв согласия</h2>
<p>Вы вправе запросить сведения об обработке, потребовать уточнения, блокирования или уничтожения данных в случаях, предусмотренных законом, а также отозвать согласие. Направьте обращение на <a href="mailto:{email}">{email}</a> с темой «Персональные данные» и сведениями, позволяющими найти ваше обращение. Вопросы, требующие идентификации, рассматриваются в порядке, предусмотренном законом. При отсутствии иных правовых оснований обработка после отзыва прекращается в установленные законом сроки.</p>
<h2>8. Изменение политики</h2><p>Актуальная редакция размещается на этой странице. При изменении целей или способов обработки информация обновляется до начала такой обработки.</p>
<p><a href="/consent/">Отдельное согласие на обработку персональных данных</a></p>'''
consent_content = f'''<h2>1. Кому и для чего даётся согласие</h2>
<p>Устанавливая отдельную галочку в форме запроса расчёта, я добровольно выражаю согласие на обработку предоставленных мной персональных данных оператором: {operator_details}. Согласие предназначено исключительно для рассмотрения моей заявки, подготовки расчёта, связи со мной и согласования возможной поставки.</p>
<h2>2. Перечень данных</h2>
<p>Имя, номер телефона, адрес электронной почты отправителя, комментарий, сведения о запрашиваемой продукции и сведения в документах, которые я самостоятельно направляю оператору и которые необходимы для указанной цели. Я не включаю избыточные данные или персональные данные третьих лиц без законного основания.</p>
<h2>3. Действия и способы обработки</h2>
<p>Согласие распространяется на получение, запись, хранение, систематизацию, уточнение, использование, блокирование и уничтожение данных, с применением средств автоматизации и без них в объёме, необходимом для указанной цели. Данные формы используются для подготовки письма в моём почтовом приложении; отправку письма и прикрепление сметы я выполняю самостоятельно.</p>
<p>Настоящее согласие не распространяется на рекламные рассылки, опубликование персональных данных и цели, не связанные с рассмотрением обращения.</p>
<h2>4. Срок и отзыв</h2>
<p>Предлагаемый срок действия согласия — до достижения цели обработки, но не более 90 дней после завершения общения по заявке без заключения договора, если согласие не будет отозвано ранее. Я вправе отозвать его, направив письмо на <a href="mailto:{email}">{email}</a> с темой «Отзыв согласия на обработку персональных данных». При наличии иных оснований, установленных законом, обработка может продолжаться в необходимом объёме.</p>
<h2>5. Подтверждение</h2>
<p>Я самостоятельно отмечаю отдельную галочку, подтверждая согласие. Отказ от согласия не мешает просматривать сайт, но не позволяет подготовить заявку через данную форму. До отправки письмо можно проверить или не отправлять.</p>
<p>Сведения о порядке обработки и правах заявителя приведены отдельно в <a href="/privacy/">политике обработки персональных данных</a>.</p>'''

def category_landing(key, data):
    crumb = breadcrumb(data["name"], "materials")
    hero = band(f'<div class="category-hero"><div class="category-hero-copy"><h1>{data["h1"]}</h1><p>{data["lead"]}</p><p class="category-region">{icon("MapPin")} Ростов-на-Дону, ЛНР и ДНР</p>{request_button("Запросить расчёт",data["task"],"cta")}</div><div class="category-hero-photo"><img src="/{data["image"]}" alt="Иллюстрация: {data["name"]}" fetchpriority="high" decoding="async"></div></div>','inner-band')
    details = ''.join(f'<article>{icon_tile("FileSearch")}<h3>{title}</h3><p>{desc}</p></article>' for title,desc in data['items'])
    content = band(headline('Что указать в ведомости','Проверяем возможность поставки по конкретным требованиям. Это не складской прайс-лист.')+f'<div class="category-detail-grid">{details}</div>')
    related = ''.join(f'<a href="{v["url"]}">{v["name"]} {icon("ArrowRight")}</a>' for k,v in category_pages.items() if k != key)
    content += band(f'<div class="category-next"><div><h2>Соберите поставку одним списком</h2><p>Укажите количество, адрес и нужную дату. Если есть смета, приложите её, а замену согласуйте отдельно.</p>{request_button("Отправить ведомость",data["task"],"cta orange")}</div><div class="category-related"><h3>Другие направления</h3>{related}<a href="/materials/">Все стройматериалы {icon("ArrowRight")}</a><a href="/dostavka/">Условия доставки {icon("ArrowRight")}</a><a href="/snabzhenie/">Комплексное снабжение {icon("ArrowRight")}</a></div></div>')
    return crumb + hero + content + contact(data['task'])

bodies = dict(home=main_home,supply=main_supply,materials=main_materials,delivery=main_delivery,about=main_about,contact=main_contact,privacy=legal_page('privacy',privacy_content),consent=legal_page('consent',consent_content))
bodies.update({key:category_landing(key,data) for key,data in category_pages.items()})
logo = (root/'logo.html').read_text()
def header(key):
    links = ''.join(f'<a href="{url}" {"aria-current=page" if key==name else ""}>{label}</a>' for name,(url,_,_,label) in pages.items() if name in primary_keys)
    return f'''<header><div class="wrap bar">{logo}<nav id="navigation">{links}</nav><div class="header-actions">
    <a class="header-phone" href="tel:{phone}" aria-label="Позвонить">{icon("Phone")}<span>Позвонить</span></a>
    <div class="header-contact"><a class="header-mail" href="mailto:{email}" aria-label="Написать на электронную почту">{icon("Mail")}<span class="write-label">Написать</span></a></div></div><button id="menu" aria-label="Меню" aria-controls="navigation" aria-expanded="false">{icon("Menu")}</button></div></header>'''
def footer():
    links = ''.join(f'<a href="{url}">{label}</a>' for name,(url,_,_,label) in pages.items() if name in primary_keys)
    return f'''<footer><div class="wrap footer-layout"><div>{logo}<p>Комплексное снабжение строительных объектов</p></div><nav aria-label="Разделы сайта">{links}</nav><div><a href="tel:{phone}">8 (929) 819-22-22</a><a href="mailto:{email}">{email}</a>
    </div></div><div class="wrap footer-bottom"><span>© 2026 ЮгПрофТорг</span><div class="footer-legal"><a href="/privacy/">Политика обработки персональных данных</a><a href="/consent/">Согласие на обработку персональных данных</a></div></div></footer>'''

policy = "default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; connect-src 'none'; style-src 'self'; img-src 'self' data:; font-src 'self'"
for key,(url,title,desc,label) in pages.items():
    canonical = origin+url
    graph = [{'@type':'Organization','@id':origin+'/#organization','name':'ЮгПрофТорг','url':origin+'/','telephone':[phone,'+79034305999'],'email':email}]
    graph.append({'@type':'WebPage','@id':canonical+'#webpage','url':canonical,'name':title,'description':desc,'inLanguage':'ru','publisher':{'@id':origin+'/#organization'}})
    if key!='home':
        crumbs=[{'@type':'ListItem','position':1,'name':'Главная','item':origin+'/'}]
        if key in category_pages: crumbs.append({'@type':'ListItem','position':2,'name':'Материалы','item':origin+'/materials/'})
        crumbs.append({'@type':'ListItem','position':len(crumbs)+1,'name':label,'item':canonical})
        graph.append({'@type':'BreadcrumbList','itemListElement':crumbs})
    if key in ['supply','delivery'] or key in category_pages:
        graph.append({'@type':'Service','name':title.split(' |')[0],'provider':{'@id':origin+'/#organization'},'url':canonical})
    schema=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False)
    robots=('noindex,follow' if key in legal_keys else 'index,follow') if public_origin else 'noindex,nofollow'
    head=f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="{policy}"><meta name="referrer" content="no-referrer"><meta name="robots" content="{robots}"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{origin}/load.webp"><link rel="preload" href="/fonts/manrope-regular.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="/design-v22.css?v=20261229-10"><script type="application/ld+json">{schema}</script></head>'''
    html=head+f'<body class="page-{key}" id="top">'+header(key)+'<main>'+bodies[key]+'</main>'+footer()+request_dialog()+'<script defer src="/site-v21.js?v=20261229-10"></script></body></html>'
    path=dist/url.strip('/')
    path.mkdir(exist_ok=True,parents=True)
    (path/'index.html').write_text(html)
(dist/'design-v22.css').write_text((root/'design.css').read_text())
(dist/'site-v21.js').write_text((root/'site.js').read_text())
(dist/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n' if public_origin else 'User-agent: *\nDisallow: /\n')
(dist/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{origin}{url}</loc></url>' for key,(url,_,_,_) in pages.items() if key not in legal_keys)+'</urlset>')
