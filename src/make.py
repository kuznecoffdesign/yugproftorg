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
    'supply': ('/snabzhenie/', 'Комплексное снабжение строительных объектов | ЮгПрофТорг', 'Комплектация объектов строительными материалами по спецификациям. Подбор, согласование аналогов, расчёт стоимости, организация поставок по графику.', 'Снабжение'),
    'materials': ('/materials/', 'Строительные материалы и оборудование в Ростове | ЮгПрофТорг', 'Сухие смеси, плитка, кровля, окна, электрика, сантехника, генераторы, инструменты и крепёж. Поставка строительных материалов по заявке в Ростове-на-Дону.', 'Материалы'),
    'delivery': ('/dostavka/', 'Доставка строительных материалов на объект | ЮгПрофТорг', 'Доставка стройматериалов собственным грузовым транспортом по Ростову-на-Дону, в ЛНР и ДНР. Стоимость рейса и график поставки по адресу объекта.', 'Доставка'),
    'about': ('/o-kompanii/', 'О компании ЮгПрофТорг — поставщик строительных материалов', 'ЮгПрофТорг — комплексное снабжение строительных объектов. Работаем с подрядчиками и застройщиками, комплектуем заявки и организуем доставку.', 'О компании'),
    'contact': ('/kontakty/', 'Контакты ЮгПрофТорг | Расчёт поставки стройматериалов', 'Телефон и электронная почта ЮгПрофТорг в Ростове-на-Дону. Отправьте спецификацию или обсудите закупку и доставку материалов на объект.', 'Контакты'),
    'privacy': ('/privacy/', 'Политика обработки персональных данных | ЮгПрофТорг', 'Порядок обработки персональных данных при обращениях в ЮгПрофТорг, права пользователей и способы связи.', 'Политика обработки персональных данных'),
    'consent': ('/consent/', 'Согласие на обработку персональных данных | ЮгПрофТорг', 'Условия согласия на обработку персональных данных для расчёта поставки и ответа на заявку.', 'Согласие на обработку персональных данных'),
}
legal_keys = {'privacy', 'consent'}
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

def photo(file, alt, cls=''):
    return f'<img class="{cls}" src="/{file}" alt="{escape(alt)}" loading="lazy" decoding="async">'

def button(text, url='#request', cls='cta'):
    return f'<a class="{cls}" href="{escape(url, quote=True)}">{text}</a>'

def band(content, cls=''):
    return f'<section class="section {cls}"><div class="wrap">{content}</div></section>'

def headline(title, text=''):
    return f'<div class="section-head"><h2>{title}</h2>{f"<p>{text}</p>" if text else ""}</div>'

def inner_hero(key, title, lead, file, alt, action='Обсудить поставку'):
    crumb = f'<div class="wrap crumb"><a href="/">Главная</a> / {pages[key][3]}</div>'
    return crumb + band(f'<div class="inner-hero"><div class="inner-copy"><h1>{title}</h1><p>{lead}</p>{button(action)}</div>{photo(file, alt)}</div>', 'inner-band')

def request_button(text='Запросить расчёт', category='', cls='cta'):
    return f'<a class="{cls}" href="#request" data-request="{escape(category,quote=True)}" aria-haspopup="dialog">{text}</a>'

def request_form(prefix):
    return f'''<form class="request-form" id="{prefix}-form">
    <input type="hidden" name="category" id="{prefix}-category">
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
      <button type="button" class="messenger-placeholder" disabled title="Ссылка появится позже">{icon("MessageCircleMore")}<span>WhatsApp</span></button>
      <button type="button" class="messenger-placeholder" disabled title="Ссылка появится позже">{icon("MessageCircleMore")}<span>MAX</span></button>
    </div>'''

def contact():
    return band(f'''<div class="inline-request" id="request">
    <div class="inline-intro"><h2>Рассчитаем поставку для вашего объекта</h2><p>Передайте список материалов или смету. Уточним наличие, стоимость и условия доставки.</p></div>
    <div class="inline-form">{request_form('inline-request')}</div>
    <div class="inline-direct"><h3>Или свяжитесь напрямую</h3>{direct_contacts(True)}</div>
    </div>''','contact-band')

def request_dialog():
    return f'''<dialog class="request-dialog" id="request-dialog" aria-labelledby="request-title">
    <div class="request-dialog-inner">
    <button class="dialog-close" type="button" aria-label="Закрыть">{icon("X")}</button>
    <h2 id="request-title">Запросить расчёт</h2>
    <p class="dialog-intro">Оставьте контакт и коротко опишите, что нужно поставить.</p>
    {request_form('request')}
    <div class="dialog-direct"><h3>Или свяжитесь напрямую</h3>{direct_contacts()}<p class="form-note">Мессенджеры скоро будут доступны.</p></div></div></dialog>'''

def facts():
    cards = [
        ('Boxes', '12 направлений', 'Стройматериалы и оборудование'),
        ('ClipboardList', 'Один поставщик', 'Комплектация всей заявки'),
        ('Truck', 'Свой транспорт', 'Доставка на стройплощадку'),
        ('MapPin', 'География поставок', 'Ростов-на-Дону, ЛНР и ДНР'),
    ]
    content = ''.join(f'<div><div class="fact-icon">{icon(sym)}</div><strong>{title}</strong><span>{copy}</span></div>' for sym,title,copy in cards)
    return band(f'<div class="facts">{content}</div>', 'facts-band')

def product_list(items, ids=False):
    return ''.join(f'<div class="product-line" {f"id={escape(anchor)}" if ids else ""}><strong>{title}</strong><span>{examples}</span></div>' for anchor,title,examples in items)

def assortment():
    controls = ''.join(f'<button type="button" class="selector-button" id="pick-{i}" aria-controls="panel-{i}"><img src="/{file}" alt="" width="48" height="48" loading="lazy" decoding="async"><span>{title}</span></button>' for i,(title,file,_) in enumerate(groups))
    panels = ''.join(f'<article class="selector-panel" id="panel-{i}" aria-labelledby="pick-{i}">{photo(file,title)}<div class="selector-copy"><h3>{title}</h3>{product_list(items)}{button("Подробнее о материалах", "/materials/#"+items[0][0], "text-link")}</div></article>' for i,(title,file,items) in enumerate(groups))
    return band('<div id="materials">'+headline('Что поставляем','В одной заявке можно объединить материалы и оборудование для разных видов работ.')+f'<div class="selector"><div class="selector-controls" aria-label="Направления поставки">{controls}</div><div class="selector-panels">{panels}</div></div></div>', 'assortment')

def split_feature(title, lead, file, alt, items, href=None, link='', reverse=False, dark=False, section_id=''):
    entries = ''.join(f'<div class="feature-item">{icon(symbol)}<div><h3>{heading}</h3><p>{body}</p></div></div>' for symbol,heading,body in items)
    cta = button(link, href, 'text-link') if href else ''
    return band(f'<div class="feature-layout {"reverse" if reverse else ""}" {f"id={section_id}" if section_id else ""}>{photo(file,alt)}<div class="feature-copy"><h2>{title}</h2><p>{lead}</p>{entries}{cta}</div></div>', 'dark-band' if dark else '')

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
        ('FileText','Стоимость','Рассчитываем по ассортименту, количеству и условиям доставки.'),
        ('CalendarDays','Сроки','Согласуем время комплектации и график рейсов.'),
        ('FileCheck2','Оплата и документы','Условия расчёта и комплект документов согласуем до заказа.'),
    ]
    content = ''.join(f'<article>{icon(sym)}<h3>{title}</h3><p>{copy}</p></article>' for sym,title,copy in items)
    return band(headline('Условия сотрудничества')+f'<div class="condition-grid">{content}</div>', 'soft-band')

def faq(items, title='Частые вопросы'):
    blocks = ''.join(f'<details><summary>{question}{icon("ChevronDown")}</summary><p>{answer}</p></details>' for question,answer in items)
    return band(f'<div class="faq-layout"><h2>{title}</h2><div class="faq-list">{blocks}</div></div>')

common_questions = [
    ('Можно заказать только часть сметы?', 'Да. Передайте перечень на один этап или несколько групп материалов.'),
    ('Можно заказать конкретную марку?', 'Да, укажите производителя и артикул. Проверим доступность. Если потребуется аналог, согласуем его с вами.'),
    ('Как узнать цену и срок поставки?', 'Пришлите спецификацию и адрес объекта. Рассчитаем доступные позиции и обсудим условия доставки.'),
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
main_home = home_hero + facts() + assortment() + split_feature('Комплексное снабжение строительных организаций','ЮгПрофТорг берёт на себя подбор, закупку и доставку материалов для вашего объекта.','supply-dispatch.webp','Иллюстрация комплектации заказа',supply_items,'/snabzhenie/','Подробнее о снабжении',dark=True) + benefits() + process() + split_feature('Доставим материалы прямо на стройку','Согласуем рейс с готовностью заказа и вашим графиком работ.','truck.webp','Иллюстрация грузовой доставки на стройку',delivery_items,'/dostavka/','Подробнее о доставке',reverse=True) + conditions() + faq(common_questions) + contact()
main_supply = inner_hero('supply','Комплексное снабжение строительных объектов','Закупайте материалы разных направлений по одной спецификации. Подберём позиции, подготовим предложение и доставим заказ на объект.','supply-dispatch.webp','Иллюстрация подготовки материалов к отгрузке','Отправить спецификацию')
main_supply += band(headline('Что входит в услугу') + '<div class="photo-cards">' + ''.join(f'<article>{photo(file,title)}<div><h3>{title}</h3><p>{copy}</p></div></article>' for file,title,copy in [('samples.webp','Подбор по спецификации','Проверяем марки, характеристики и количество. Предлагаем варианты при необходимости.'),('m5.webp','Закупка и комплектация','Собираем согласованный заказ из разных товарных групп.'),('g5.webp','Организация поставки','Согласуем стоимость рейса, дату и адрес приёмки.')]) + '</div>')
main_supply += benefits() + process()
main_supply += split_feature('Что получите в коммерческом предложении','По расчёту можно сверить заказ с вашей сметой и согласовать его перед закупкой.','samples.webp','Образцы материалов и чертёж', [('ListChecks','Перечень материалов','Состав и количество позиций, доступных для заказа.'),('FileText','Стоимость','Цена на согласованные материалы и стоимость доставки.'),('CalendarDays','Условия поставки','Доступность, возможные сроки и порядок отгрузки.')],reverse=True,dark=True,section_id='po-smete')
main_supply += conditions() + faq(common_questions) + contact()
# Catalogue has full, visible product names, with illustrative examples inside the expandable sections.
catalog = ''
for i,(title,file,items) in enumerate(groups):
    tags = ' · '.join(x[1] for x in items)
    catalog += f'<details class="catalog-group"><summary>{photo(file,title)}<div><h2>{title}</h2><p>{tags}</p></div><span class="expand-icon">{icon("Plus")}</span></summary><div class="catalog-content"><div>{product_list(items,True)}<p class="small-note">Примеры позиций. Конкретную номенклатуру, наличие и цену проверяем по заявке.</p>{request_button("Запросить расчёт",title)}</div>{photo(file,title)}</div></details>'
main_materials = inner_hero('materials','Строительные материалы и оборудование','Комплектуем заявки подрядчиков и застройщиков по 12 товарным направлениям. Подбираем позиции по проекту и организуем доставку на объект.','samples.webp','Образцы строительных материалов и проект','Запросить расчёт')
main_materials += band(headline('Ассортимент','Откройте нужное направление, чтобы посмотреть группы товаров.')+'<div class="catalog-list" id="materials">'+catalog+'</div>', 'catalog-band')
material_uses = [
    ('g0.webp','Отделка помещений','Сухие смеси, плитка и стеновые покрытия. Комплектуем заявку на черновую и чистовую отделку.'),
    ('roof-window.webp','Кровля и остекление','Кровельные материалы, комплектующие и оконные блоки по проектным требованиям.'),
    ('g2.webp','Инженерные системы','Электрика, сантехника, генераторы и слаботочное оборудование для инженерных работ.'),
]
main_materials += band(headline('Материалы для разных этапов строительства','Не нужно искать поставщика под каждый вид работ. Объедините потребности нескольких этапов в одной спецификации.')+'<div class="photo-cards">'+''.join(f'<article>{photo(file,title)}<div><h3>{title}</h3><p>{copy}</p></div></article>' for file,title,copy in material_uses)+'</div>')
main_materials += split_feature('Подберём материалы под требования проекта','Работаем со спецификациями, ведомостями и списками закупки. Уточняем позиции до согласования заказа.','supply-dispatch.webp','Иллюстрация комплектации заказа',[
    ('FileSearch','Конкретные марки и артикулы','Проверяем доступность нужных позиций по вашей заявке.'),
    ('ListChecks','Аналоги по согласованию','Если точная позиция недоступна, обсудим подходящую замену по характеристикам и цене.'),
    ('Boxes','Комплектация заявки','Собираем согласованный ассортимент из разных товарных групп.')],'/snabzhenie/','Подробнее о комплексном снабжении',dark=True)
main_materials += band(headline('Как формируется стоимость закупки','Рассчитываем предложение индивидуально — только по согласованному перечню и условиям поставки.')+'<div class="material-cost-grid"><article>'+icon('ListChecks')+'<h3>Ассортимент и объём</h3><p>Наименования, марки и количество необходимых позиций.</p></article><article>'+icon('CalendarDays')+'<h3>Наличие и сроки</h3><p>Возможность поставки выбранных материалов к нужной дате.</p></article><article>'+icon('Truck')+'<h3>Адрес доставки</h3><p>Объём груза, маршрут и график отгрузки. Доставляем собственным транспортом.</p></article></div>','soft-band')
main_materials += faq([('Можно заказать материалы разных групп одновременно?','Да, пришлите общий список. Согласуем комплект поставки по всем нужным направлениям.'),('Есть ли фиксированный прайс-лист?','Стоимость и наличие уточняем по конкретному перечню, объёму и срокам закупки.'),('Обязательно ли иметь готовую смету?','Нет. Для начала достаточно списка позиций и ориентировочного объёма. Остальные детали уточним при обсуждении.'),('Можно ли получить материалы поэтапно?','Да, обсудим график поставок с учётом готовности заказа и адреса объекта.'),('Как заказать продукцию конкретной марки?','Укажите марку, производителя или артикул. Проверим доступность и согласуем варианты.')]) + contact()

main_delivery = inner_hero('delivery','Доставка строительных материалов на объект','Организуем поставки своим грузовым транспортом. Ростов-на-Дону, ЛНР и ДНР. Стоимость рейса и время приёмки согласуем вместе с заказом.','truck.webp','Иллюстрация доставки материалов','Уточнить доставку')
main_delivery += band(headline('География поставок')+'<div class="region-grid"><article>Ростов-на-Дону</article><article>ЛНР</article><article>ДНР</article></div>')
main_delivery += split_feature('Организуем поставки под график стройки','Обсудим, какие материалы следует привезти первым рейсом и когда площадка готова их принять.','g5.webp','Иллюстрация транспорта на строительной площадке',delivery_items,reverse=True,dark=True)
main_delivery += band(headline('Как рассчитывается доставка','Стоимость согласуем по адресу, объёму груза и условиям приёмки.')+'<div class="condition-grid"><article>'+icon('MapPin')+'<h3>Адрес</h3><p>Населённый пункт, точка въезда и маршрут.</p></article><article>'+icon('Boxes')+'<h3>Объём заказа</h3><p>Количество, вес и габариты материалов.</p></article><article>'+icon('Truck')+'<h3>Условия приёмки</h3><p>Время доступа, место разгрузки и требования к машине.</p></article></div>','soft-band')
main_delivery += faq([('Можно разбить поставку на несколько рейсов?', 'Обсудим партии и даты по вашей ведомости. Стоимость каждого рейса согласуем заранее.'),('Как узнать стоимость доставки?', 'Назовите адрес объекта и объём материалов. Уточним возможность и стоимость рейса.'),('Как принимают груз?', 'Согласуем время приёмки, контакт ответственного и условия разгрузки до выезда.')])+contact()
main_about = inner_hero('about','ЮгПрофТорг — поставщик для строительных организаций','Помогаем подрядчикам и застройщикам комплектовать объекты материалами и оборудованием. Работаем по заявке и организуем собственную логистику.','m5.webp','Иллюстрация склада строительных материалов','Связаться с нами')
main_about += facts() + split_feature('Берём на себя закупочную часть проекта','Вы определяете требования и объёмы. Мы подбираем материалы, согласуем предложение и организуем поставку.','supply-dispatch.webp','Иллюстрация комплектации материалов',supply_items,'/snabzhenie/','Наша услуга',dark=True)
main_about += band(headline('Для кого работаем')+'<div class="condition-grid"><article>'+icon('Building2')+'<h3>Застройщики</h3><p>Снабжение строительных объектов по ведомости.</p></article><article>'+icon('Boxes')+'<h3>Генподрядчики</h3><p>Согласование разных закупок и общего графика поставок.</p></article><article>'+icon('ListChecks')+'<h3>Подрядные организации</h3><p>Материалы на отдельный этап или вид работ.</p></article></div>','soft-band')
main_about += band('<div class="compact-cta"><div><h2>Презентация компании</h2><p>Направления поставки, формат работы и контактные данные.</p></div>'+button('Открыть PDF','/yugproftorg.pdf')+'</div>')+contact()
main_contact = '<div class="wrap crumb"><a href="/">Главная</a> / Контакты</div>'+band('<div class="catalog-heading"><h1>Контакты ЮгПрофТорг</h1><p>Обсудите закупку с отделом снабжения или отправьте готовую спецификацию.</p></div><div class="contact-grid"><article>'+icon('Phone')+'<h2>Телефоны</h2><a href="tel:'+phone+'">8 (929) 819-22-22</a><a href="tel:+79034305999">8 (903) 430-59-99</a></article><article>'+icon('Mail')+'<h2>Почта</h2><a href="mailto:'+email+'">'+email+'</a><p>Для заявки со сметой укажите объект и желаемую дату поставки.</p></article><article>'+icon('MapPin')+'<h2>География</h2><p>Ростов-на-Дону, ЛНР и ДНР</p><a class="text-link" href="/dostavka/">Подробнее о доставке</a></article></div>')+band('<div class="compact-cta"><div><h2>Документы для первого обращения</h2><p>Пришлите ведомость или воспользуйтесь бланком. Реквизиты и условия сделки можно запросить по телефону или почте.</p></div>'+button('Скачать бланк Excel','/zayavka.xlsx')+'</div>','soft-band')+contact()
def legal_page(key, content):
    draft_note = '' if legal_approved else '<p class="legal-draft"><strong>Проект для закрытого предпросмотра.</strong> Реквизиты оператора и фактические условия обработки должны быть подтверждены до публичного запуска. Документ пока не утверждён.</p>'
    return '<div class="wrap crumb"><a href="/">Главная</a> / '+pages[key][3]+'</div>'+band(f'<article class="legal-document"><h1>{pages[key][3]}</h1><p class="legal-date">Редакция от {legal_version}</p>{draft_note}{content}</article>','legal-band')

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
bodies = dict(home=main_home,supply=main_supply,materials=main_materials,delivery=main_delivery,about=main_about,contact=main_contact,privacy=legal_page('privacy',privacy_content),consent=legal_page('consent',consent_content))
logo = (root/'logo.html').read_text()
def header(key):
    links = ''.join(f'<a href="{url}" {"aria-current=page" if key==name else ""}>{label}</a>' for name,(url,_,_,label) in pages.items() if name not in legal_keys and name!='home')
    return f'''<header><div class="wrap bar">{logo}<nav id="navigation">{links}</nav><div class="header-actions">
    <a class="header-phone" href="tel:{phone}" aria-label="Позвонить">{icon("Phone")}<span>Позвонить</span></a>
    <details class="header-contact" id="header-contact"><summary class="header-mail" aria-label="Написать нам">{icon("Mail")}<span class="write-label">Написать</span>{icon("ChevronDown")}</summary>
    <div class="contact-popover">
      <a href="mailto:{email}">{icon("Mail")}<span>Электронная почта</span></a>
      <button type="button" disabled title="Ссылка появится позже">{icon("MessageCircleMore")}<span>WhatsApp</span></button>
      <button type="button" disabled title="Ссылка появится позже">{icon("MessageCircleMore")}<span>MAX</span></button>
    </div></details></div><button id="menu" aria-label="Меню" aria-controls="navigation" aria-expanded="false">{icon("Menu")}</button></div></header>'''
def footer():
    links = ''.join(f'<a href="{url}">{label}</a>' for name,(url,_,_,label) in pages.items() if name not in legal_keys and name!='home')
    return f'''<footer><div class="wrap footer-layout"><div>{logo}<p>Комплексное снабжение строительных объектов</p></div><nav aria-label="Разделы сайта">{links}</nav><div><a href="tel:{phone}">8 (929) 819-22-22</a><a href="mailto:{email}">{email}</a>
    <div class="footer-social" aria-label="Мессенджеры"><button type="button" disabled title="Ссылка появится позже">{icon("MessageCircleMore")}WhatsApp</button><button type="button" disabled title="Ссылка появится позже">{icon("MessageCircleMore")}MAX</button></div></div></div><div class="wrap footer-bottom"><span>© 2026 ЮгПрофТорг</span><div class="footer-legal"><a href="/privacy/">Политика обработки персональных данных</a><a href="/consent/">Согласие на обработку персональных данных</a></div></div></footer>'''

policy = "default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; connect-src 'none'; style-src 'self'; img-src 'self' data:; font-src 'self'"
for key,(url,title,desc,label) in pages.items():
    canonical = origin+url
    graph = [{'@type':'Organization','@id':origin+'/#organization','name':'ЮгПрофТорг','url':origin+'/','telephone':[phone,'+79034305999'],'email':email}]
    if key!='home':
        graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Главная','item':origin+'/'},{'@type':'ListItem','position':2,'name':label,'item':canonical}]})
    if key in ['supply','delivery']:
        graph.append({'@type':'Service','name':title.split(' |')[0],'provider':{'@id':origin+'/#organization'},'url':canonical})
    schema=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False)
    robots='index,follow' if public_origin else 'noindex,nofollow'
    head=f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="{policy}"><meta name="referrer" content="no-referrer"><meta name="robots" content="{robots}"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{origin}/load.webp"><link rel="preload" href="/fonts/manrope-regular.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="/design-v22.css?v=20261222-4"><script type="application/ld+json">{schema}</script></head>'''
    html=head+f'<body class="page-{key}" id="top">'+header(key)+'<main>'+bodies[key]+'</main>'+footer()+request_dialog()+'<script defer src="/site-v21.js"></script></body></html>'
    path=dist/url.strip('/')
    path.mkdir(exist_ok=True,parents=True)
    (path/'index.html').write_text(html)
(dist/'design-v22.css').write_text((root/'design.css').read_text())
(dist/'site-v21.js').write_text((root/'site.js').read_text())
(dist/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n' if public_origin else 'User-agent: *\nDisallow: /\n')
(dist/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{origin}{url}</loc></url>' for url,_,_,_ in pages.values())+'</urlset>')
