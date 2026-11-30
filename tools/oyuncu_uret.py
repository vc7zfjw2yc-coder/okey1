"""Yönetici sürümünden (index.html) Oyuncu sürümünü üretir: oyuncu/ klasörü.
Kullanım: python3 tools/oyuncu_uret.py   (oyun kodunda her değişiklikten sonra)"""
import json, os, re, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = os.path.join(R, 'oyuncu')
os.makedirs(O, exist_ok=True)
s = open(os.path.join(R, 'index.html'), encoding='utf-8').read()
s = s.replace('<meta name="apple-mobile-web-app-title" content="Okey Yönetici Ali Kıyak">', '<meta name="apple-mobile-web-app-title" content="Okey Oyuncu">')
s = s.replace('<title>Okey Yönetici Ali Kıyak</title>', '<title>Okey Oyuncu</title>')
s = s.replace('<meta name="theme-color" content="#0d3b2a">', '<meta name="theme-color" content="#14305a">')
s = s.replace('<script>\n\'use strict\';', '<script>window.OKEY_MODE = \'player\';</script>\n<script>\n\'use strict\';', 1)
assert "OKEY_MODE = 'player'" in s
open(os.path.join(O, 'index.html'), 'w', encoding='utf-8').write(s)
m = json.load(open(os.path.join(R, 'manifest.json'), encoding='utf-8'))
m.update(name='Okey Oyuncu', short_name='Okey Oyuncu', theme_color='#14305a', background_color='#14305a')
json.dump(m, open(os.path.join(O, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
sw = open(os.path.join(R, 'sw.js'), encoding='utf-8').read()
sw = re.sub(r"const C = 'okey-v(\d+)';", r"const C = 'okey-oyuncu-v\1';", sw)
open(os.path.join(O, 'sw.js'), 'w', encoding='utf-8').write(sw)
print('oyuncu/ üretildi')
