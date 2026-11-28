"""Run archive UI in real Chromium with an injected synthetic extension bridge; no live account."""
import json, pathlib, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
EXT=pathlib.Path(__file__).resolve().parents[1]/'extension'
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']); c=b.new_context(accept_downloads=True)
    c.add_init_script('''window.chrome={tabs:{query:async()=>[{id:1}],sendMessage:async(id,m)=>{
    const ok=data=>({ok:true,data}); if(m.op==='connect')return ok({account:'fixture',projects:[]});
    if(m.op==='list')return ok({items:m.archived?[]:[{id:'first',title:'First',update_time:1700000010},{id:'second',title:'Second',update_time:1700000010}],total:m.archived?0:2});
    if(m.op==='tree'){if(m.id==='second'&&!localStorage.unblock)return {ok:false,error:'HTTP 429',status:429,retryAfter:'1'};
    return ok({id:m.id,title:m.id,update_time:1700000010,current_node:'a',mapping:{a:{id:'a',parent:null,children:[],message:{id:'a',author:{role:'user'},content:{parts:[m.id==='first'?'needle test':'second text']}}}}});}
    return {ok:false,error:'Unexpected operation'};}}};''')
    def serve(route):
        name=route.request.url.split('/')[-1]
        file=EXT/name
        if not file.is_file(): return route.abort()
        route.fulfill(path=file,content_type={'html':'text/html','js':'application/javascript','css':'text/css'}.get(file.suffix[1:],'application/octet-stream'))
    c.route('https://mnemosyne.test/**',serve)
    app=c.new_page();errors=[];app.on('pageerror',lambda e:errors.append(str(e)));app.goto('https://mnemosyne.test/archive.html')
    app.locator('#connect').click();app.wait_for_function("document.querySelector('#connection').textContent.startsWith('CONNECTED')")
    app.locator('#sync').click();app.wait_for_function("document.querySelector('#status').textContent.includes('No conversation bodies downloaded')");app.wait_for_function("document.querySelector('#counts').textContent.includes('0 saved · 2 indexed · 0 approved pending')")
    app.on('dialog',lambda d:d.accept());app.locator('#search').fill('First');app.locator('#list input').check();app.locator('#downloadSelected').click();app.wait_for_function("document.querySelector('#counts').textContent.includes('1 saved · 2 indexed · 0 approved pending')")
    app.locator('#search').fill('Second');app.locator('#list input').check();app.locator('#downloadSelected').click();app.wait_for_function("document.querySelector('#status').textContent.includes('Rate limit')");app.wait_for_function("document.querySelector('#counts').textContent.includes('1 saved · 2 indexed · 1 approved pending')")
    app.evaluate("localStorage.unblock='yes'");app.reload();app.locator('#connect').click();app.wait_for_function("document.querySelector('#connection').textContent.startsWith('CONNECTED')");app.locator('.toolmenu summary').click();app.locator('#resume').click();app.locator('.toolmenu summary').click();app.wait_for_function("document.querySelector('#counts').textContent.includes('2 saved · 2 indexed · 0 approved pending')")
    app.locator('#search').fill('needle');app.locator('.entry').click();app.locator('.inspector-message > summary').first.click();assert 'needle test' in app.locator('.source').first.inner_text()
    app.locator('#inspectFind').fill('unmatched');assert '0 / 1' in app.locator('.inspect-count').inner_text();app.locator('#inspectFind').fill('');app.locator('#expandMessages').click();assert app.locator('.inspector-message[open]').count()==1
    app.evaluate("DB.put('settings',{key:'annotations:fixture',items:{first:{favorite:true,tags:['test']}}})");app.evaluate('refresh()');app.locator('.toolmenu summary').click()
    with app.expect_download() as d: app.locator('#backup').click()
    path=pathlib.Path(d.value.path());data=json.loads(path.read_text());assert len(data['records'])==2 and len(data['catalog'])==2 and data['annotations']['first']['favorite']
    app.locator('#file').set_input_files(path);app.wait_for_function("document.querySelector('#status').textContent.includes('Imported 2 records')")
    app.wait_for_function("annotations.first?.favorite===true");assert not errors,errors
    print('PASS: UI, real IndexedDB, simulated rate limit, reload/resume, search, JSON backup/import')
    b.close()

