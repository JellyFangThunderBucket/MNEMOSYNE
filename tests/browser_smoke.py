"""Offline end-to-end integration test with synthetic ChatGPT HTTP responses."""
import json, pathlib, tempfile
from playwright.sync_api import sync_playwright
EXT=pathlib.Path(__file__).resolve().parents[1]/'extension'
def msg(id,role,text): return {'id':id,'author':{'role':role},'content':{'parts':[text]}}
def raw(id,title,txt): return {'id':id,'title':title,'current_node':'b','create_time':1700000000,'update_time':1700000010,'mapping':{'r':{'id':'r','parent':None,'children':['a'],'message':None},'a':{'id':'a','parent':'r','children':['b'],'message':msg('a','user',txt)},'b':{'id':'b','parent':'a','children':[],'message':msg('b','assistant','hello')}}}
with sync_playwright() as p, tempfile.TemporaryDirectory() as profile:
    ctx=p.chromium.launch_persistent_context(profile,executable_path='/usr/bin/chromium',headless=False,ignore_default_args=['--disable-extensions'],args=['--no-sandbox',f'--disable-extensions-except={EXT}',f'--load-extension={EXT}'])
    worker=ctx.service_workers[0] if ctx.service_workers else ctx.wait_for_event('serviceworker',timeout=15000)
    extid=worker.url.split('/')[2]
    rate={'blocked':True}
    def route(r):
        from urllib.parse import urlparse,parse_qs
        u=urlparse(r.request.url); q=parse_qs(u.query)
        if u.path=='/api/auth/session': data={'user':{'id':'synthetic'},'accessToken':'test-only'}
        elif u.path=='/backend-api/conversations': data={'items':[] if q.get('is_archived')==['true'] else [{'id':'first','title':'First','update_time':1700000010},{'id':'second','title':'Second','update_time':1700000010}],'total':0 if q.get('is_archived')==['true'] else 2}
        elif u.path=='/backend-api/conversation/first': data=raw('first','First','needle test')
        elif u.path=='/backend-api/conversation/second':
            if rate['blocked']: return r.fulfill(status=429,headers={'Retry-After':'1'},json={})
            data=raw('second','Second','second text')
        elif u.path=='/': return r.fulfill(status=200,content_type='text/html',body='<html><body>Mock ChatGPT</body></html>')
        else: return r.fulfill(status=404,json={})
        return r.fulfill(json=data)
    ctx.route('https://chatgpt.com/**',route)
    source=ctx.new_page();source.goto('https://chatgpt.com/');source.wait_for_timeout(500)
    app=ctx.new_page();app.goto(f'chrome-extension://{extid}/archive.html')
    errors=[];app.on('pageerror',lambda e:errors.append(str(e)))
    app.locator('#connect').click();app.wait_for_function("document.querySelector('#connection').textContent.startsWith('CONNECTED')")
    app.locator('#sync').click();app.wait_for_function("document.querySelector('#status').textContent.includes('No conversation bodies downloaded')");app.wait_for_function("document.querySelector('#counts').textContent.includes('0 saved · 2 indexed · 0 approved pending')")
    app.on('dialog',lambda d:d.accept());app.locator('#search').fill('First');app.locator('#list input').check();app.locator('#downloadSelected').click();app.wait_for_function("document.querySelector('#counts').textContent.includes('1 saved · 2 indexed · 0 approved pending')")
    app.locator('#search').fill('Second');app.locator('#list input').check();app.locator('#downloadSelected').click();app.wait_for_function("document.querySelector('#status').textContent.includes('Rate limit')");app.wait_for_function("document.querySelector('#counts').textContent.includes('1 saved · 2 indexed · 1 approved pending')")
    rate['blocked']=False;app.reload();app.locator('#connect').click();app.wait_for_function("document.querySelector('#connection').textContent.startsWith('CONNECTED')");app.locator('#resume').click();app.wait_for_function("document.querySelector('#counts').textContent.includes('2 saved · 2 indexed · 0 approved pending')")
    app.locator('#search').fill('needle');app.locator('.entry').click();assert 'needle test' in app.locator('#messages').inner_text()
    with app.expect_download() as d: app.locator('#backup').click()
    backup=pathlib.Path(d.value.path());assert len(json.loads(backup.read_text())['records'])==2
    app.locator('#file').set_input_files(backup);app.wait_for_function("document.querySelector('#status').textContent.includes('Imported 2 records')")
    assert not errors,errors
    print('PASS: extension loads, connects to mock, saves, stops on 429, reloads, resumes, searches, exports, imports')
    ctx.close()
