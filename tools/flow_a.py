def run(pg, shot):
    if 'localhost' not in pg.url:
        pg.goto('http://localhost:8770/a/')
    pg.wait_for_selector('.tile')
    pg.wait_for_timeout(400); shot('a-1-select')
    pg.click('.tile[data-id=fever]')
    pg.click('.tile[data-id=throat]')
    pg.wait_for_timeout(400); shot('a-2-selected')
    pg.click('#cta')
    pg.wait_for_timeout(400); shot('a-3-results')
    pg.click('#cta')
    pg.wait_for_selector('.showcard')
    pg.wait_for_timeout(400); shot('a-4-show')
