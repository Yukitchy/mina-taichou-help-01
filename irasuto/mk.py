"""案5×いらすとや 5案を生成。python3 irasuto/mk.py（リポジトリ直下）
骨格は案5のまま。各案の差は CSS・章扉(op)・window.V（描画差し替え）だけ"""
import os
D = os.path.dirname(os.path.abspath(__file__))

HEAD = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<title>Feeling sick in Japan?</title><link rel="icon" href="../../favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../shared.css"><link rel="stylesheet" href="../guide.css">
<style>.il{display:block;object-fit:contain}%s</style></head><body><div class="app">'''

SEARCH = '''<label class="search"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
<input id="q" type="search" placeholder="Type a symptom — fever, throat, 熱…" autocomplete="off" enterkeyhint="search" aria-label="Search symptoms"></label>
<ul class="chips" id="chips"></ul>'''

TAIL = '''<section class="ch" id="phrases">%(op_ph)s<p class="lab">Phrases</p><hr class="rule"><div id="ph"></div></section>
<section class="ch" id="doctor">%(op_dr)s<p class="lab">When to see a doctor</p><hr class="rule"><div id="tiers"></div></section>
<section class="ch" id="emergency">%(op_em)s<p class="lab">Emergency</p><hr class="rule"><div id="ct"></div></section>
<section class="ch" id="disc"><p class="lab">Disclaimer</p><hr class="rule"><p class="disc" id="d0"></p>
<p class="credit">Illustrations: いらすとや (irasutoya.com)</p></section>
<div class="bar"><button class="b-show" id="go" aria-disabled="true">%(go)s</button><button class="b-sos" data-sos>SOS</button></div>
<div class="show" id="show" role="dialog" aria-modal="true" aria-label="Show to pharmacist"><div class="show-in showcard" id="sc"></div></div>
</div>
<script src="../../data.js"></script><script>%(js)s</script><script src="../guide.js"></script>
</body></html>
'''

def page(css, top, js, op_ph='', op_dr='', op_em='', go='<span class="t">Show to pharmacist (0)</span>', after_search=''):
    hdr = '<header>' + top + SEARCH + '</header>' + after_search + '<div id="res" aria-live="polite"></div>'
    return HEAD % css + hdr + TAIL % dict(op_ph=op_ph, op_dr=op_dr, op_em=op_em, go=go, js=js)

TITLE = '<p class="lab">Pharmacy guide · Japan</p><h1>Feeling sick in Japan?</h1>'
LEDE = '<p class="lede">Pick what hurts. See common medicines and show your phone to the pharmacist.</p>'
I = lambda k, c='': f'<img class="il {c}" src="../img/{k}.webp" alt="" decoding="async">'

V = {}

# 1 症状タイルが絵 ─ 選ぶ所を絵にする。英語の症状名が浮かばなくても絵で選べる
V['1'] = page(
    css='''.chips{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.chip.tile{width:100%;position:relative;flex-direction:column;align-items:stretch;gap:8px;min-height:0;padding:12px 12px 12px;border-radius:var(--r);background:#fff;text-align:left}
.tile .il{width:100%;height:92px}
.tile .nm{display:flex;flex-direction:column;font-size:15px;font-weight:600;line-height:1.3}
.tile .nm .ja{font-size:12px;color:var(--sub);font-weight:500}
.tile .ck{position:absolute;top:8px;right:8px;width:24px;height:24px;border-radius:50%;border:1px solid var(--line);background:#fff;display:grid;place-items:center}
.chip.tile[aria-pressed=true]{background:var(--acc-soft);border-color:var(--acc);box-shadow:inset 0 0 0 1px var(--acc);color:var(--ink)}
.chip.tile[aria-pressed=true] .ja{color:var(--sub)}
.chip.tile[aria-pressed=true] .ck{background:var(--acc);border-color:var(--acc)}
.sym-h{align-items:center}.sym-h .il{width:44px;height:44px;flex:none}.sym-h h2{flex:1}''',
    top=TITLE + LEDE,
    js='''window.V={
chip:(s,on,dim)=>`<li><button class="chip tile${dim?' dim':''}" data-chip="${s.id}" aria-pressed="${on}"><span class="ck">${CK}</span>${pic(s.id)}<span class="nm">${esc(s.en)}<span class="ja">${esc(s.ja)}</span></span></button></li>`,
sym:(s,on)=>D.sym(s,on).replace('<div class="sym-h">','<div class="sym-h">'+pic(s.id))};''')

# 2 章扉の挿絵 ─ ガイドブックの章扉に大きな挿絵。読み物としての「今どこ」を絵で示す
OP = lambda n, k, t, s: f'<figure class="op"><figcaption><span class="no">{n}</span><span class="tt">{t}</span><span class="ss">{s}</span></figcaption>{I(k)}</figure>'
V['2'] = page(
    css='''.op{display:grid;grid-template-columns:1fr 132px;align-items:end;gap:12px;margin:0 0 16px;padding:18px 16px 16px;background:#fff;border:1px solid var(--line);border-radius:var(--r)}
.op .il{width:132px;height:120px}
.op figcaption{display:flex;flex-direction:column;gap:4px}
.op .no{font-size:40px;font-weight:700;line-height:1;letter-spacing:-.03em;color:var(--acc)}
.op .tt{font-size:20px;font-weight:700;line-height:1.25;letter-spacing:-.015em}
.op .ss{font-size:14px;color:var(--sub);line-height:1.4}
#emergency .op .no{color:var(--sos)}
header .op{margin-top:24px}
.op+.lab{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}''',
    top=TITLE + LEDE + OP('01', 'pharmacy', 'Find your medicine', 'Search or tap a symptom.'),
    js='window.V={};',
    op_ph=OP('02', 'pharmacist', 'At the counter', 'Point at a phrase, or read it out.'),
    op_dr=OP('03', 'doctor', 'Pharmacy or doctor?', 'Signs that medicine is not enough.'),
    op_em=OP('04', 'ambulance', 'Emergency', 'Free numbers. Tap to call.'))

# 3 見せるカードに絵 ─ 店員が受け取る画面に絵。日本語が読めない側・言葉が足りない側の両方の確認に効く
V['3'] = page(
    css='''.chip{padding-left:6px}.chip .il{width:32px;height:32px;border-radius:50%;background:#fff;padding:2px}
.chip[aria-pressed=true] svg{display:none}
#go{gap:10px}#go .il{width:30px;height:30px;border-radius:50%;background:#fff;padding:2px}
#go[aria-disabled=true] .il{opacity:.5}
.show-top .il{width:40px;height:40px}
.show-top .lab{flex:1;margin-left:10px}
.srow{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line)}
.srow .il{width:96px;height:96px;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:6px}
.srow .say{font-size:26px}
.srow .say-ro{margin:2px 0 0}
.mh{display:flex;align-items:center;gap:10px;margin-top:22px}.mh .il{width:36px;height:36px}.mh .lab{color:var(--sub)}''',
    top=TITLE + '<p class="lede">Pick what hurts. Your phone turns into a picture card for the pharmacist.</p>',
    go=I('showphone') + '<span class="t">Show to pharmacist (0)</span>',
    js='''window.V={
chip:(s,on,dim)=>`<li><button class="chip${dim?' dim':''}" data-chip="${s.id}" aria-pressed="${on}">${pic(s.id)}${esc(s.en)} <span class="ja">${esc(s.ja)}</span></button></li>`,
card:(ss,meds)=>`<div class="show-top">${pic('pharmacist')}<p class="lab">Show this to the pharmacist</p><button class="close" id="x">Close</button></div>
<div style="margin-top:8px;border-top:2px solid var(--ink)">${ss.map(s=>`<div class="srow">${pic(s.id)}<div><p class="say">${esc(s.say.ja)}</p><p class="say-ro">${esc(s.say.ro)}</p></div></div>`).join('')}</div>
<p class="ask">${esc(H.ask.ja)}</p><p class="say-ro">${esc(H.ask.ro)}</p>
<div class="mh">${pic('pills')}<p class="lab">I was thinking of</p></div>
<ul class="mlist">${meds.map(m=>`<li><div class="med-ja">${esc(m.ja)}</div></li>`).join('')}</ul>
<p class="disc" style="margin-top:18px">${esc(H.disclaimer)}</p>`};''')

# 4 手順を絵で ─ 上に3コマの使い方、進むと今のコマが光る。緊急の章も「電話する順」を絵で
STEPS = '<ol class="steps" id="steps">' + ''.join(
    f'<li data-st="{i}"><span class="n">{i}</span>{I(k)}<span class="c">{t}</span></li>'
    for i, k, t in ((1, 'cold', 'Tap what hurts'), (2, 'pills', 'See medicines'), (3, 'showphone', 'Show the pharmacist'))) + '</ol>'
V['4'] = page(
    css='''.steps{list-style:none;margin:0 0 22px;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;counter-reset:s}
.steps li{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px;padding:12px 6px 10px;background:#fff;border:1px solid var(--line);border-radius:var(--r);text-align:center;transition:border-color .2s,background .2s}
.steps .il{width:100%;height:64px}
.steps .c{font-size:13px;font-weight:600;line-height:1.25}
.steps .n{position:absolute;top:6px;left:8px;font-size:12px;font-weight:700;color:var(--sub)}
.steps li.now{border-color:var(--acc);box-shadow:inset 0 0 0 1px var(--acc)}
.steps li.now .n{color:var(--acc)}
.steps li.done{background:var(--acc-soft);border-color:var(--acc-soft)}
.steps li.done .n{color:var(--acc)}
.est{display:grid;grid-template-columns:24px 72px 1fr;gap:12px;align-items:center;padding:14px 0;border-top:1px solid var(--line);color:inherit;text-decoration:none}
.est:first-of-type{border-top:0}
.est .k{font-size:12px;font-weight:700;color:var(--sub)}
.est .il{width:72px;height:64px}
.est .n{display:block;font-size:24px;font-weight:700;letter-spacing:-.02em}
.est.red .n{color:var(--sos)}
.est .e{display:block;font-weight:600;font-size:15px}.est .s{display:block;font-size:12px;color:var(--sub)}''',
    top=TITLE + LEDE + STEPS,
    js='''const EI={'119':'call119','#7119':'hotline','050-3816-2787':'tourist'},EW={'119':'If it is serious','#7119':'If you are not sure','050-3816-2787':'If you need English'};let EN=0;
window.V={
ct:c=>`<a class="est${c.sos?' red':''}" href="tel:${esc(c.tel)}"><span class="k">${++EN}</span>${pic(EI[c.n])}<span><span class="s">${EW[c.n]}</span><span class="n">${esc(c.n)}</span><span class="e">${esc(c.en)}</span><span class="s">${esc(c.sub)}</span></span></a>`,
after:(sel,showing)=>{const st=showing?3:sel.size?2:1;document.querySelectorAll('#steps li').forEach(li=>{const i=+li.dataset.st;li.className=i<st?'done':i===st?'now':''})}};''')

# 5 受診の目安と緊急を絵で ─ 「家で休む／病院／119」を信号のように絵で判断
TRI = '<nav class="tri" aria-label="Quick check">' + ''.join(
    f'<a href="#doctor" class="q-{c}">{I(k)}<span>{t}</span></a>'
    for c, k, t in (('wait', 'rest', 'Rest'), ('clinic', 'doctor', 'Doctor'), ('sos', 'ambulance', 'Call 119'))) + '</nav>'
V['5'] = page(
    css='''.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:0 0 20px}
.tri a{display:flex;flex-direction:column;align-items:center;gap:6px;padding:10px 6px 10px;border-radius:var(--r);background:#fff;border:1px solid var(--line);border-top:4px solid;text-decoration:none;color:var(--ink);font-size:13px;font-weight:600}
.tri .il{width:100%;height:56px}
.q-wait{border-top-color:var(--acc)!important}.q-clinic{border-top-color:var(--warn)!important}.q-sos{border-top-color:var(--sos)!important}
.tier{display:grid;grid-template-columns:88px 1fr;gap:14px;align-items:start;padding:14px 14px 14px 12px;border-left:4px solid;background:#fff;border-radius:0 var(--r) var(--r) 0}
.tier .il{width:88px;height:80px}
.tier ul{padding-left:16px}
.see{display:grid;grid-template-columns:36px 1fr;gap:10px;align-items:center;border-left:0;padding-left:0}
.see .il{width:36px;height:36px}
.cte{display:grid;grid-template-columns:64px 1fr;gap:14px;align-items:center;min-height:44px;padding:14px 0;border-top:1px solid var(--line);color:inherit;text-decoration:none}
.cte:first-of-type{border-top:0}.cte .il{width:64px;height:56px}
.cte .n{display:block;font-size:26px;font-weight:700;letter-spacing:-.02em}.cte.red .n{color:var(--sos)}
.cte .e{display:block;font-weight:600;font-size:15px}.cte .s{display:block;font-size:12px;color:var(--sub)}''',
    top=TITLE + LEDE + TRI,
    js='''const TI={wait:'rest',clinic:'doctor',sos:'ambulance'},EI={'119':'call119','#7119':'hotline','050-3816-2787':'tourist'};
window.V={
sym:(s,on)=>D.sym(s,on).replace('<p class="see"><b>See a doctor if</b>',`<p class="see">${pic('doctor')}<span><b>See a doctor if</b>`).replace(/<\\/p><\\/article>$/,'</span></p></article>'),
tier:(k,t,a)=>`<div class="tier t-${k}">${pic(TI[k])}<div><h3>${t}</h3><ul>${a.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div></div>`,
ct:c=>`<a class="cte${c.sos?' red':''}" href="tel:${esc(c.tel)}">${pic(EI[c.n])}<span><span class="n">${esc(c.n)}</span><span class="e">${esc(c.en)}</span><span class="s">${esc(c.sub)}</span></span></a>`};''')

for k, html in V.items():
    os.makedirs(f'{D}/{k}', exist_ok=True)
    open(f'{D}/{k}/index.html', 'w').write(html)
print('ok', list(V))

# 見比べボード
B = [('1','症状タイルが絵','8つの症状を、いらすとやの絵がついた大きなタイルで選びます。結果の各症状の見出しにも同じ絵を添えています。','英語の症状名が浮かばなくても、絵を見て選べる。一番わかりやすい。','タイルが2列×4段あり、薬の結果は1画面ぶん下に出る。選ぶと下のボタンの数字が増えるので、結果が出たことは分かる。'),
('2','章扉の挿絵','案5の4つの章（薬をさがす・薬局で使うフレーズ・受診の目安・緊急）の頭に、番号と大きな挿絵の扉を置きました。旅のガイドブックと同じ見せ方です。','長いページを読んでいても、絵で「今どの章か」が分かる。案5の読み物らしさを一番残している。','症状ボタンは文字のまま。選ぶ場面には絵がない。'),
('3','見せるカードに絵','店員に見せる画面で、日本語の文の横に症状の絵が大きく出ます。症状ボタンと「Show to pharmacist」ボタンにも小さな絵があります。','日本語が読めない側と店員側の両方が、絵で同じ症状を指せる。レジ前の確認が早い。','ボタンの絵は32pxと小さい。選ぶ場面のわかりやすさは案1に負ける。'),
('4','手順を3コマの絵で','上に「① 症状を押す ② 薬を見る ③ 店員に見せる」の3コマを置き、今いるコマが緑に光ります。緊急の章も 119／#7119／英語ホットライン を「重い時／迷う時／英語が要る時」の順に絵で並べました。','初めて開いた人でも、何をすればいいか絵で先に分かる。','3コマで最初の画面の上側が埋まり、症状ボタンが少し下がる。'),
('5','受診の目安と緊急を絵で','上に「休む・病院・119」の3枚の絵を信号の色で並べ、押すと受診の目安の章へ飛びます。目安の3段階、各症状の「See a doctor if」、緊急連絡先にも絵をつけました。','「薬で様子を見るか、病院か」を絵で判断できる。安全面に一番強い。','症状ボタンと見せる画面は文字のまま。')]
sec=''.join(f'''<section class="v" id="v{n}"><div><div class="vh"><b>{n}</b><div><h2>{t}</h2><p>{d}</p></div></div>
<dl><dt>狙い</dt><dd>{a}</dd><dt>弱いところ</dt><dd>{w}</dd></dl>
<div class="links"><a href="{n}/" target="_blank" rel="noopener">単独で開く ↗</a><button onclick="document.querySelector('#v{n} iframe').src='{n}/'">最初から</button></div></div>
<iframe src="{n}/" loading="lazy" title="案5-{n}"></iframe></section>''' for n,t,d,a,w in B)
main=open(os.path.join(D,'..','index.html')).read()
css=main[main.index('<style>'):main.index('</style>')+8]
U='https://yukitchy.github.io/mina-taichou-help-01/irasuto/'
open(f'{D}/index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>体調不良お助けサイト 案5×いらすとや 5案 | 見比べボード</title><link rel="icon" href="../favicon.svg">
<meta name="description" content="案5「ガイドブック＋検索」にいらすとやの絵を入れた5案。絵の使い方だけを変えています。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:title" content="体調不良お助けサイト 案5×いらすとや 5案">
<meta property="og:description" content="絵で症状を選ぶ／章扉の挿絵／見せるカードに絵／手順を3コマで／受診の目安を絵で。スマホでそのまま触れます。"><meta property="og:image" content="{U}og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700;900&family=Inter:wght@700&display=swap">
{css}</head><body>
<header><h1 style="word-break:keep-all">体調不良お助けサイト<wbr> 案5×いらすとや<wbr> 5案</h1>
<p>土台は案5「ガイドブック＋検索」です。縦にスクロールして読む1ページで、検索での絞り込み、画面下に固定の「Show to pharmacist」と赤い「SOS」、フレーズ・受診の目安・緊急連絡先の章立てはそのまま残しています。5案で変えたのは、いらすとやの絵をどこに置いて、何を分かりやすくするかだけです。</p>
<p>素材は5案合わせて20点です（いらすとやの規約で、商用デザインは20点まで無料。同じ絵は何度使っても1点と数えます）。クレジットは義務ではありませんが、各ページの最後に入れています。</p>
<p><b>番号で選んでください。</b>組み合わせもできます（例: 1のタイル＋3の見せるカード）。</p>
<nav class="toc">{''.join(f'<a href="#v{n}"><b>{n}</b>{t}</a>' for n,t,*_ in B)}</nav></header>
{sec}
<footer><p>中身（症状8つ・薬の例・フレーズ8つ・受診の目安3段階・緊急連絡先3件・免責文）は最初の5案と共通です。<a href="../">最初の5案のボードへ</a></p>
<p>絵: いらすとや（irasutoya.com）。使った20点の元の題名は img/SOURCES.json にあります。このボードは検索に出ない設定です。</p></footer>
</body></html>''')
print('board ok')
