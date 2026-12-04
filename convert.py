"""把 ../offline/src.html 轉成 slidev 的 slides.md 與 styles/index.css。用法：python convert.py"""
import re, sys, pathlib
here = pathlib.Path(__file__).parent
sys.path.insert(0, str(here.parent / 'offline'))
from render import render
src = render((here.parent / 'offline' / 'src.html').read_text(encoding='utf-8'))

# ---- CSS ----
a = src.index('<style>\n:root') + 8; b = src.index('</style>', a)
css = src[a:b]
css = css.replace('html,body,.reveal-viewport{background:var(--bg);}', '')
css = re.sub(r'\.reveal \.slides section\{[^}]*\}\n', '', css)
css = re.sub(r'\.reveal \.(progress|slide-number)\{[^}]*\}\n', '', css)
css = css.replace('.reveal .slides{text-align:left;}\n', '')
css = css.replace('.reveal{font-family:var(--font);color:var(--ink);font-size:34px;}',
                  '.slidev-layout{font-family:var(--font)!important;color:var(--ink);font-size:34px;background:var(--bg)!important;padding:118px 72px 40px!important;position:relative;text-align:left;line-height:1.45;}')
css = css.replace('.reveal ', '.slidev-layout ')
css += '''
.slidev-layout h1{font-size:2.2em!important;line-height:1.2!important;}
.slidev-layout h2{font-size:1.5em!important;line-height:1.3!important;}
.slidev-layout h3{font-size:1.05em!important;}
.slidev-layout h1,.slidev-layout h2,.slidev-layout h3{margin:0 0 .45em!important;font-weight:900!important;}
.slidev-layout p{margin:.3em 0!important;}
.slidev-layout ul{list-style:none!important;margin:0!important;padding:0!important;}
.slidev-layout li{margin:.4em 0!important;}
.pg{height:100%;}
.slidev-layout h1 + p{opacity:1!important;}
.slidev-vclick-target{transition:opacity .35s ease;}
.slidev-vclick-hidden{opacity:0!important;}
'''
(here / 'styles' / 'index.css').write_text(css, encoding='utf-8')

# ---- 投影片 ----
head = '''---
theme: default
title: 小安的情緒急救任務
colorSchema: light
aspectRatio: 16/9
canvasWidth: 1280
transition: fade
routerMode: hash
fonts:
  provider: none
drawings:
  enabled: false
download: false
layout: default
---
'''
out = [head]
for i, body in enumerate(re.findall(r'<section>\n(.*?)\n</section>', src, re.S), 1):
    notes = re.search(r'<aside class="notes">(.*?)</aside>', body, re.S).group(1).strip()
    body = re.sub(r'\s*<aside class="notes">.*?</aside>', '', body, flags=re.S)
    body = re.sub(r'<div class="breath fragment" data-breath="3">.*?<div class="cnt"></div>\s*</div>', '<div v-click="1" style="flex:none"><Breath :at="1" /></div>', body, flags=re.S)
    def conv(m):
        tag = re.sub(r'\s*data-fragment-index="\d+"', '', m.group(0))
        tag = re.sub(r'\bfragment\b ?', '', tag).replace(' "', '"').replace('class=""', '')
        return tag[:-1].rstrip() + ' v-click="1">'
    body = re.sub(r'<[a-z0-9]+\b[^>]*\bfragment\b[^>]*>', conv, body)
    body = re.sub(r'<div class="timer idle" data-sec="(\d+)"><span class="t">.*?</span></div>', r'<Timer :sec="\1" :at="1" />', body)
    body = '\n'.join(l.strip() for l in body.split('\n') if l.strip())
    out.append(('' if i == 1 else '---\n\n') + f'<div class="pg">\n{body}\n</div>\n\n<!--\n{notes}\n-->\n\n')
(here / 'slides.md').write_text(''.join(out), encoding='utf-8')
print('ok', i)
