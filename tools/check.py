"""5案を「症状→薬→見せる画面」まで通す。iPhone(WebKit)とPC(Chromium)。
usage: (リポジトリ直下で) python3 -m http.server 8770 & python3 tools/check.py"""
import sys, importlib.util
from playwright.sync_api import sync_playwright
U = 'http://localhost:8770/'
ok = True
with sync_playwright() as p:
    for eng, dev, tag in ((p.webkit, p.devices['iPhone 13'], 'sp'), (p.chromium, {'viewport': {'width': 1440, 'height': 900}}, 'pc')):
        b = eng.launch()
        for k in 'abcde':
            spec = importlib.util.spec_from_file_location(k, f'tools/flow_{k}.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
            pg = b.new_page(**dev); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(U + k + '/', wait_until='networkidle'); pg.wait_for_timeout(500)
            pg.screenshot(path=f'shots/{k}-{tag}-0.png')
            sos = pg.locator('[data-sos]').first.is_visible()
            try:
                m.run(pg, (lambda n, k=k: pg.screenshot(path=f'shots/{k}-{tag}-{n}.png')) if tag == 'sp' else (lambda n: None))
                pg.wait_for_timeout(500); meds = pg.locator('.showcard:visible .med-ja').count()
                pg.screenshot(path=f'shots/{k}-{tag}-show.png')
            except Exception as e:
                meds = 0; errs.append(repr(e)[:300])
            good = sos and meds >= 2 and not errs; ok &= good
            print(tag, k, 'OK' if good else 'NG', f'sos={sos} meds={meds}', errs[:2]); pg.close()
        b.close()
sys.exit(0 if ok else 1)
