"""5案を iPhone(WebKit) で「検索→症状2つ→薬→見せる画面→閉じる→SOS」まで通す。
usage: (リポジトリ直下で) python3 -m http.server 8771 & python3 irasuto/check.py"""
import sys
from playwright.sync_api import sync_playwright
U='http://localhost:8771/irasuto/';ok=True
with sync_playwright() as p:
  for eng,dev,tag in ((p.webkit,p.devices['iPhone 13'],'sp'),(p.chromium,{'viewport':{'width':390,'height':844},'device_scale_factor':2,'is_mobile':True,'has_touch':True},'and')):
    b=eng.launch()
    for k in '12345':
        pg=b.new_page(**dev);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        bad=[];pg.on('response',lambda r:r.status>=400 and bad.append(r.url))
        pg.goto(U+k+'/',wait_until='networkidle');pg.wait_for_timeout(400)
        S=lambda n:pg.screenshot(path=f'irasuto/shots/{k}-{tag}-{n}.png')
        S('0');pg.screenshot(path=f'irasuto/shots/{k}-{tag}-full.png',full_page=True)
        try:
            pg.fill('#q','熱');pg.wait_for_timeout(200);srch=pg.locator('#res .sym').count();pg.fill('#q','')
            pg.tap('[data-chip=fever]');pg.tap('[data-chip=throat]');pg.wait_for_timeout(300)
            pg.locator('#res').scroll_into_view_if_needed();S('1-res');res=pg.locator('#res .sym').count()
            pg.tap('#go');pg.wait_for_selector('#show.open');pg.wait_for_timeout(300);S('2-show')
            meds=pg.locator('.showcard .med-ja').count();imgs=pg.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth).length")
            pg.tap('#x');pg.wait_for_timeout(200);pg.tap('[data-sos]');pg.wait_for_timeout(900);S('3-sos')
            top=pg.evaluate("document.querySelector('#emergency').getBoundingClientRect().top")
            ovf=pg.evaluate("document.documentElement.scrollWidth>innerWidth")
        except Exception as e: errs.append(repr(e)[:200]);srch=res=meds=imgs=top=ovf=-1
        good=srch==1 and res==2 and meds>=5 and imgs==0 and -2<=top<200 and not ovf and not errs and not bad;ok&=good
        print(tag,k,'OK' if good else 'NG',f'search熱={srch} res={res} meds={meds} brokenimg={imgs} sosTop={top:.0f} overflow={ovf}',errs[:2],bad[:2]);pg.close()
    b.close()
sys.exit(0 if ok else 1)
