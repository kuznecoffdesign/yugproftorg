"""Rebuild the development-only GitHub Pages preview without accepting real enquiries."""
from pathlib import Path
import os, re, subprocess, sys
root=Path(__file__).resolve().parent
docs=root/'docs'
base='/yugproftorg'
url='https://kuznecoffdesign.github.io'+base
env=dict(os.environ,OUTPUT_DIR=str(docs))
env.pop('PUBLIC_ORIGIN',None)
env.pop('LEGAL_APPROVED',None)
subprocess.run([sys.executable,str(root/'src/make.py')],env=env,check=True)
original='https://yugproftorg-supply-18.kuznecoff-design.chatgpt.site'
for p in docs.rglob('*.html'):
    s=p.read_text()
    s=re.sub(r'((?:href|src)=")/(?!/)',r'\1'+base+'/',s)
    s=s.replace(original,url)
    p.write_text(s)
for p in docs.glob('*.css'):
    s=p.read_text().replace("url('/","url('"+base+"/").replace('url("/','url("'+base+'/')
    p.write_text(s)
for p in docs.glob('*.js'):
    s=p.read_text()
    s=s.replace("feedback.textContent = 'Письмо подготовлено. Проверьте его в почтовом приложении, приложите смету при необходимости и нажмите «Отправить».';", "feedback.textContent = 'Тестовый предпросмотр. Заявка не отправлена.';")
    s=s.replace('window.location.href = href;', '// Preview only: no message or personal data is transmitted.')
    p.write_text(s)
p=docs/'sitemap.xml';p.write_text(p.read_text().replace(original,url))
(docs/'.nojekyll').write_text('')

# Responsive QA in the actual preview browser: same-origin independent viewport widths.
qa = docs/'mobile-preview.html'
qa.write_text("""<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>ЮгПрофТорг — проверка адаптива</title><style>*{box-sizing:border-box}body{margin:0;background:#e8e8e6;font:14px system-ui;color:#242625}header{padding:12px 20px;display:flex;align-items:center;gap:12px;flex-wrap:wrap;background:white}select{font:inherit;padding:8px;border:1px solid #aaa;border-radius:6px}.frames{display:flex;gap:12px;align-items:flex-start;padding:12px;overflow-x:auto}.panel{flex:none}.panel h2{font-size:14px;margin:0 0 6px}iframe{display:block;height:calc(100vh - 95px);min-height:540px;border:1px solid #bcbcb8;background:white}.panel output{display:block;margin:4px 0;font-size:12px}</style></head><body><header><strong>Проверка адаптива · development</strong><label>Страница <select id="page"><option value="">Главная</option><option value="snabzhenie/">Снабжение</option><option value="materials/">Материалы</option><option value="materials/santehnika/">Сантехника</option><option value="materials/elektrika/">Электрика</option><option value="materials/krepezh/">Крепёж</option><option value="dostavka/">Доставка</option><option value="o-kompanii/">О компании</option><option value="kontakty/">Контакты</option><option value="privacy/">Политика</option><option value="consent/">Согласие</option></select></label><span>Три независимых браузерных окна; без эмуляции iOS.</span></header><main class="frames"><section class="panel"><h2>320 px</h2><iframe title="320 px" width="320" src="./?qa=320"></iframe><output></output></section><section class="panel"><h2>390 px</h2><iframe title="390 px" width="390" src="./?qa=390"></iframe><output></output></section><section class="panel"><h2>430 px</h2><iframe title="430 px" width="430" src="./?qa=430"></iframe><output></output></section></main><script>const frames=[...document.querySelectorAll('iframe')];const revision=new URLSearchParams(location.search).get('v')||'current';function loadPage(path){frames.forEach(f=>f.src='./'+path+'?qa='+f.width+'&v='+encodeURIComponent(revision));}document.querySelector('#page').addEventListener('change',e=>loadPage(e.target.value));for(const f of frames)f.addEventListener('load',()=>{function report(){const d=f.contentDocument;if(!d)return;const w=d.documentElement.clientWidth,s=d.documentElement.scrollWidth;f.nextElementSibling.textContent='Ширина: '+w+' / '+s+(w===s?' — без горизонтального переполнения':' — переполнение');}report();requestAnimationFrame(report);});loadPage(document.querySelector('#page').value);</script></body></html>""",encoding='utf-8')
