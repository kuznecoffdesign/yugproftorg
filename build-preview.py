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
    s=re.sub(r'((?:href|src)=")/(?!/)',r'\1'+base[1:]+'/',s)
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
