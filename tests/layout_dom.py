"""Network-free real Chromium workspace test using local archive fixtures."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re, json
ext=Path(__file__).resolve().parents[1]/'extension'
html=re.sub(r'<script[^>]*></script>','',(ext/'archive.html').read_text()).replace('<link rel="stylesheet" href="archive.css">','').replace('<link rel="stylesheet" href="themes.css">','').replace('<link rel="stylesheet" href="atlas.css">','')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844}); errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(html);page.add_style_tag(content=(ext/'archive.css').read_text());page.add_style_tag(content=(ext/'themes.css').read_text())
    for script in ['core.js','search.js','inspector.js','advanced.js','atlas.js']:page.add_script_tag(content=(ext/script).read_text())
    page.add_script_tag(content='''const fixture={id:'one',title:"God's Need for Humans",update_time:1700000000,current_node:'a',mapping:{a:{id:'a',parent:null,children:[],message:{id:'a',author:{role:'user'},content:{parts:['needle test']}}}}};const DB={key:(a,id)=>a+'|'+id,all:async(store)=>store==='settings'?[{key:'account:fixture',account:'fixture',label:'Fixture'}]:store==='summaries'?[MN.summary(fixture,{})]:store==='catalog'?Array.from({length:70},(_,i)=>({id:'row'+i,meta:{title:'Catalog item '+i,update_time:1700000000}})):[],get:async()=>({id:'one',raw:fixture,meta:{}})};''')
    page.add_script_tag(content=(ext/'archive.js').read_text());page.wait_for_function("document.querySelector('#resultCount').textContent.includes('71 MATCHES')")
    assert not page.locator('#progress').is_visible() and not page.locator('#pause').is_visible()
    assert not page.locator('.result-actions').is_visible() and not page.locator('#resume').is_visible()
    assert page.locator('#headerVersion').inner_text()=='M / '+json.loads((ext/'manifest.json').read_text())['version'] and page.locator('footer').count()==0
    search=page.locator('#search'); result=page.locator('.results'); assert search.bounding_box()['x']+search.bounding_box()['width'] < result.bounding_box()['x']
    assert page.evaluate('document.documentElement.scrollWidth===innerWidth && document.documentElement.scrollHeight===innerHeight')
    page.locator('#list').evaluate('(el)=>el.scrollTop=500');assert page.locator('#list').evaluate('(el)=>el.scrollTop')>0
    before=search.bounding_box()['y'];page.locator('.filter-scroll').evaluate('(el)=>el.scrollTop=400');assert search.bounding_box()['y']==before
    search.fill('gods need for humans');assert '1 MATCHES' in page.locator('#resultCount').inner_text();assert page.locator('#list').evaluate('(el)=>el.scrollTop')==0
    assert not page.locator('.pager').is_visible()
    page.locator('.entry').click();page.locator('#backResults').wait_for();assert not page.locator('.recordtools').is_visible();assert not result.is_visible();page.locator('.inspector-message > summary').click();assert 'needle test' in page.locator('.source').first.inner_text()
    page.locator('#backResults').click();assert result.is_visible();assert search.input_value()=='gods need for humans'
    page.set_viewport_size({'width':390,'height':350});page.wait_for_function("document.body.classList.contains('compact-height')");assert result.bounding_box()['height']>180;assert search.is_visible();assert page.locator('#list').is_visible()
    page.set_viewport_size({'width':1200,'height':800});page.wait_for_function("!document.body.classList.contains('compact-height')");assert result.is_visible() and page.locator('article').is_visible();assert page.locator('article').bounding_box()['x']>result.bounding_box()['x'];assert not errors,errors
    print('PASS: 390px mobile split, independent scrolling, live search, inspector/back, short keyboard-like viewport and desktop three panes')
    b.close()
