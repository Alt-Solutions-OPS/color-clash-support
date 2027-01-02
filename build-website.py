"""Builds website/ (https://colorclash.alt-apps.tech) from the game's screenshots.
Usage: python3 build-website.py <path to color-clash-brain-rush>"""
import json, sys
from pathlib import Path
from PIL import Image

GAME, OUT = Path(sys.argv[1]), Path(__file__).parent / 'website'
URL = 'https://colorclash.alt-apps.tech/'
STORE = 'https://apps.apple.com/app/color-clash-brain-rush/id6831843756'
SUPPORT = 'https://alt-solutions-ops.github.io/color-clash-support/'
SHOTS = [('dark', '4-gameplay'), ('dark-assist', '4-gameplay'), ('light', '6-results'), ('light', '2-menu')]
COLORS = [('RED', 'أحمر', '#ff5d6c'), ('BLUE', 'أزرق', '#5a9aff'), ('GREEN', 'أخضر', '#4ccb7f'), ('YELLOW', 'أصفر', '#ffd23f')]
T = {
 'en': dict(dir='ltr', url=URL, other='/ar/', ol='ar', on='العربية', name='Color Clash',
  title='Color Clash – Brain Rush: a fast color and word game',
  desc='Color Clash is a 60-second brain game. Does the meaning of the top word match the ink of the bottom word? Free for iPhone and iPad, in English and Arabic.',
  h='Read the word. Trust the ink.',
  p='Does the meaning of the top word match the ink color of the bottom word? Ignore what the bottom word says. You have 60 seconds.',
  get='Get it on the App Store', free='Free, with ads between some rounds. No account needed.',
  meaning='Meaning', ink='Ink color', yes='Yes', no='No', right='Correct', wrong='Not this time', tryit='Try it',
  how='How a round works', steps=[('Compare','Look at the meaning of the top word and the ink of the bottom word.'),('Answer fast','Correct answers in a row raise your score multiplier. A wrong answer resets it.'),('Beat your best','After 60 seconds you see your score, accuracy and longest streak.')],
  shots='See the game', alts=['A round in play: the top word and the ink of the bottom word','Color assist: a shape for each color','The results of a round','The main menu'],
  more='Good to know', facts=['Color assist adds a shape to each color, for people who have difficulty telling colors apart.','The game plays offline, in English and Arabic, with light and dark themes.','Your scores and settings stay on your device. Google shows the ads, and they are not personalised.'],
  pol='Privacy policy', sup='Support', by='An Alt Apps game', tm='App Store, iPhone and iPad are trademarks of Apple Inc.'),
 'ar': dict(dir='rtl', url=URL + 'ar/', other='/', ol='en', on='English', name='صراع الألوان',
  title='صراع الألوان – تحدي الدماغ: لعبة سريعة للكلمات والألوان',
  desc='صراع الألوان لعبة ذكاء مدتها 60 ثانية: هل معنى الكلمة العليا يطابق لون حبر الكلمة السفلى؟ مجانية للآيفون والآيباد، بالعربية والإنجليزية.',
  h='اقرأ الكلمة، وصدّق اللون',
  p='هل معنى الكلمة العليا يطابق لون حبر الكلمة السفلى؟ تجاهل ما تقوله الكلمة السفلى. أمامك 60 ثانية.',
  get='نزّلها من App Store', free='مجانية مع إعلانات بين بعض الجولات، وبدون حساب.',
  meaning='المعنى', ink='لون الحبر', yes='نعم', no='لا', right='صحيح', wrong='ليس هذه المرة', tryit='جرّبها',
  how='كيف تسير الجولة', steps=[('قارن','انظر إلى معنى الكلمة العليا ولون حبر الكلمة السفلى.'),('أجب بسرعة','الإجابات الصحيحة المتتالية تزيد مضاعف النقاط، والإجابة الخاطئة تعيده من البداية.'),('حطّم أفضل نتيجة','بعد 60 ثانية ترى نقاطك ودقتك وأطول سلسلة لك.')],
  shots='شاهد اللعبة', alts=['جولة لعب: الكلمة العليا ولون حبر الكلمة السفلى','مساعدة الألوان: شكل لكل لون','نتيجة الجولة','القائمة الرئيسية'],
  more='معلومات تهمك', facts=['مساعدة الألوان تضيف شكلًا لكل لون، لمن يصعب عليه التمييز بين الألوان.','تعمل اللعبة بلا إنترنت، بالعربية والإنجليزية، وبمظهر فاتح أو داكن.','تبقى نتائجك وإعداداتك على جهازك. تعرض Google الإعلانات، وهي غير مخصّصة لك.'],
  pol='سياسة الخصوصية', sup='الدعم', by='إحدى ألعاب Alt Apps', tm='App Store وiPhone وiPad علامات تجارية لشركة Apple Inc.')}
CSS = '''*{box-sizing:border-box;min-width:0}html{-webkit-text-size-adjust:100%}
body{margin:0;background:#11121a;color:#f5f5fa;font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans Arabic",Tahoma,Arial,sans-serif;overflow-x:clip}
img{max-width:100%;height:auto;display:block}a{color:inherit}.b{padding:clamp(36px,5vw,72px) max(5vw,18px)}.w{max-width:1080px;margin:auto}
.top{padding-top:20px}nav{display:flex;justify-content:space-between;align-items:center;font-weight:700}nav span{display:flex;gap:12px;align-items:center;font-size:20px}nav img{width:44px;border-radius:10px;border:1px solid #ffffff33}nav a{padding:10px 0}
.hero{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(28px,6vw,80px);align-items:center;margin-top:36px}
h1{font-size:clamp(36px,5.4vw,60px);line-height:1.1;margin:0 0 18px;font-weight:800;text-wrap:balance}[dir=rtl] h1{line-height:1.3}.hero p{max-width:32em;margin:0 0 22px;font-size:18px}.get{display:inline-block;background:#5a9aff;color:#11121a;font-weight:800;text-decoration:none;padding:15px 26px;border-radius:16px}.get:hover{background:#7db0ff}.hero small{display:block;font-size:15px;color:#adb1c8;margin-top:10px}
.game{background:#1d1f2c;border-radius:28px;padding:20px;text-align:center}.card{background:#11121a;border-radius:18px;padding:14px 10px 20px;margin-bottom:12px}.card span{display:block;color:#adb1c8;font-size:15px}.card b{font-size:clamp(38px,5vw,54px);line-height:1.3;font-weight:800}
.ans{display:grid;grid-template-columns:1fr 1fr;gap:12px}button{font:inherit;font-weight:800;font-size:20px;padding:14px;border:0;border-radius:16px;background:#33364a;color:#fff;cursor:pointer}button:first-child{background:#f5f5fa;color:#11121a}button:hover{opacity:.88}#r{min-height:1.6em;margin:12px 0 0;font-weight:700}
a:focus-visible,button:focus-visible,.s:focus-visible{outline:3px solid #5a9aff;outline-offset:3px}
h2{font-size:clamp(26px,3.4vw,38px);line-height:1.25;margin:0 0 24px;font-weight:800}ol{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px}h3{margin:0 0 6px;font-size:20px;line-height:1.35}li p{margin:0}
.l{background:#f2efe8;color:#16171f}.bl{background:#5a9aff;color:#11121a}.s{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}.s img{border-radius:22px}.f p{max-width:40em;margin:0 0 14px}
footer{font-size:15px;border-top:1px solid #33364a}footer p{margin:0 0 10px}footer a{margin-inline-end:20px;display:inline-block;padding:6px 0}
@media(max-width:760px){.hero,ol{grid-template-columns:minmax(0,1fr)}ol{gap:22px}.s{display:flex;overflow-x:auto;padding-bottom:12px}.s img{flex:0 0 220px;width:220px}}'''
JS = '''const C=%s,L=%s,$=i=>document.getElementById(i),R=n=>Math.floor(Math.random()*n);let ok;
function next(){const m=R(C.length);ok=Math.random()<.5;const k=ok?m:(m+1+R(C.length-1))%%C.length;$('m').textContent=C[m][0];$('i').textContent=C[R(C.length)][0];$('i').style.color=C[k][1]}
function a(v){$('r').textContent=v===ok?L.right:L.wrong;next()}$('y').onclick=()=>a(true);$('n').onclick=()=>a(false);next()'''

(OUT / 'img').mkdir(parents=True, exist_ok=True)
(OUT / 'ar').mkdir(exist_ok=True)
icon = Image.open(GAME / 'Assets/ColorClash/Art/Icon/app-icon.png').convert('RGB')
icon.resize((180, 180), Image.LANCZOS).save(OUT / 'img/icon.png')
icon.resize((630, 630), Image.LANCZOS).save(OUT / 'img/share.jpg', quality=88)
for l, t in T.items():
    for n, (theme, shot) in enumerate(SHOTS, 1):
        im = Image.open(GAME / f'docs/screenshots/360x640/{l}-{theme}/{shot}.png').convert('RGB')
        im.thumbnail((640, 1390), Image.LANCZOS)
        im.save(OUT / f'img/{l}-{n}.webp', quality=84, method=6)
    iw, ih = Image.open(OUT / f'img/{l}-1.webp').size
    steps = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in t['steps'])
    imgs = ''.join(f'<img src="/img/{l}-{n}.webp" width="{iw}" height="{ih}" loading="lazy" alt="{a}">' for n, a in enumerate(t['alts'], 1))
    facts = ''.join(f'<p>{x}</p>' for x in t['facts'])
    data = json.dumps([[c[l == 'ar'], c[2]] for c in COLORS], ensure_ascii=False)
    js = JS % (data, json.dumps({k: t[k] for k in ('right', 'wrong')}, ensure_ascii=False))
    (OUT / ('' if l == 'en' else 'ar') / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="{l}" dir="{t['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['desc']}">
<link rel="canonical" href="{t['url']}"><link rel="alternate" hreflang="en" href="{URL}"><link rel="alternate" hreflang="ar" href="{URL}ar/">
<link rel="icon" href="/img/icon.png"><link rel="apple-touch-icon" href="/img/icon.png"><meta name="apple-itunes-app" content="app-id=6831843756"><meta name="theme-color" content="#11121a">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:url" content="{t['url']}"><meta property="og:image" content="{URL}img/share.jpg">
<style>{CSS}</style></head><body>
<header class="b top"><div class="w"><nav><span><img src="/img/icon.png" width="44" height="44" alt="">{t['name']}</span><a href="{t['other']}" lang="{t['ol']}" hreflang="{t['ol']}">{t['on']}</a></nav>
<div class="hero"><div><h1>{t['h']}</h1><p>{t['p']}</p><a class="get" href="{STORE}">{t['get']}</a><small>{t['free']}</small></div>
<div class="game" role="group" aria-label="{t['tryit']}"><div class="card"><span>{t['meaning']}</span><b id="m"></b></div><div class="card"><span>{t['ink']}</span><b id="i"></b></div><div class="ans"><button id="y">{t['yes']}</button><button id="n">{t['no']}</button></div><p id="r" role="status">{t['tryit']}</p></div></div></div></header>
<main><section class="b l"><div class="w"><h2>{t['how']}</h2><ol>{steps}</ol></div></section>
<section class="b bl"><div class="w"><h2>{t['shots']}</h2><div class="s" tabindex="0" role="region" aria-label="{t['shots']}">{imgs}</div></div></section>
<section class="b f"><div class="w"><h2>{t['more']}</h2>{facts}</div></section></main>
<footer class="b"><div class="w"><p><a href="{SUPPORT}privacy.html">{t['pol']}</a><a href="{SUPPORT}">{t['sup']}</a><a href="https://alt-apps.tech/">{t['by']}</a></p><p>{t['tm']}</p></div></footer>
<script>{js}</script></body></html>
''', encoding='utf-8')
(OUT / 'app-ads.txt').write_text('google.com, pub-4141072400967441, DIRECT, f08c47fec0942fa0\n')
