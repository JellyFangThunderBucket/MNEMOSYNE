from pathlib import Path
from playwright.sync_api import sync_playwright
import re
ext=Path(__file__).resolve().parents[1]/'extension'
html=re.sub(r'<script[^>]*></script>|<link rel="stylesheet"[^>]*>','',(ext/'archive.html').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,reduced_motion='reduce');errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_default_timeout(5000);page.set_content(html)
 for css in ['archive.css','themes.css','atlas.css']:page.add_style_tag(content=(ext/css).read_text())
 for js in ['core.js','search.js','inspector.js','advanced.js','atlas.js']:page.add_script_tag(content=(ext/js).read_text())
 page.add_script_tag(content='''const cat=[{id:'a',meta:{title:'Grace and Faith',create_time:'2026-07-10'}},{id:'b',meta:{title:'Faith and Grace',create_time:'2026-09-04'}},{id:'c',meta:{title:'Music and Grace',create_time:'2026-10-01'}}];const DB={key:(a,id)=>a+'|'+id,all:async(s)=>s==='settings'?[{key:'account:fixture',account:'fixture',label:'Fixture'}]:s==='catalog'?cat:[],get:async()=>null,put:async()=>{},putMany:async()=>{}};''')
 for js in ['archive.js','workspace.js']:page.add_script_tag(content=(ext/js).read_text())
 page.wait_for_function("document.querySelector('#resultCount').textContent.includes('3 MATCHES')")
 tools=page.locator('.toolmenu');tools.locator(':scope > summary').tap();assert tools.evaluate('(e)=>e.open');assert not page.locator('#backup').is_visible();page.locator('.toolgroup summary').tap();assert page.locator('#backup').is_visible() and page.locator('#import').is_visible();page.locator('header h1').tap();assert not tools.evaluate('(e)=>e.open')
 tools.locator(':scope > summary').tap();page.locator('#vaultOpen').tap();assert not tools.evaluate('(e)=>e.open') and page.locator('#utility').is_visible()
 page.locator('#utilityTabs').get_by_text('Graph',exact=True).tap();assert page.locator('.atlas-node').count()==3;assert page.locator('.atlas-edge').count()==1;assert page.locator('.atlas-heading').count()==0;assert page.locator('.atlas-controls select').count()==2
 assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
 page.locator('[data-node="faith"] circle').tap();assert '2 matching records' in page.locator('.atlas-detail').inner_text();assert page.locator('.atlas-record').count()==2
 page.locator('.atlas-hit').first.tap();assert '2 records contain both' in page.locator('.atlas-detail').inner_text();assert page.locator('.atlas-record a').first.get_attribute('href') in ['https://chatgpt.com/c/a','https://chatgpt.com/c/b']
 page.locator('[data-node="grace"]').press('Enter');page.get_by_role('button',name='Explore neighborhood').tap();assert page.locator('.atlas-node').count()==2
 page.get_by_role('button',name='Overview').tap();assert page.locator('.atlas-node').count()==3
 page.locator('.atlas-tools').get_by_role('button',name='+',exact=True).tap();assert '125%' in page.locator('.atlas-tools').inner_text();page.locator('.atlas-tools').get_by_role('button',name='Fit',exact=True).tap();assert '100%' in page.locator('.atlas-tools').inner_text()
 node=page.locator('[data-node="grace"]');old=node.get_attribute('transform');circle=node.locator('circle').bounding_box();x=circle['x']+circle['width']/2;y=circle['y']+circle['height']/2;page.mouse.move(x,y);page.mouse.down();page.mouse.move(x+30,y+15,steps=5);page.mouse.up();assert old!=node.get_attribute('transform')
 page.locator('.atlas-more summary').tap();page.locator('.atlas-advanced input[type=date]').nth(1).fill('2026-09-04');assert '2 records' in page.locator('.atlas-metrics').inner_text();assert page.locator('.atlas-node').count()==2
 page.get_by_role('button',name='Clear dates').tap();assert '3 records' in page.locator('.atlas-metrics').inner_text();page.locator('.atlas-advanced input[type=range]').first.fill('0');page.wait_for_function("document.querySelector('.atlas-metrics').textContent.startsWith('1 records')")
 page.get_by_role('button',name='Clear dates').tap();page.locator('.atlas-tools').get_by_role('button',name='Play').tap();page.wait_for_timeout(100);page.locator('.atlas-tools').get_by_role('button',name='Pause').tap();page.locator('.atlas-tools').get_by_role('button',name='Play').tap()
 page.locator('#utilityTabs').get_by_text('Stats',exact=True).tap();assert page.locator('.atlas').count()==0
 page.locator('#utilityClose').tap();assert page.locator('#search').is_visible();tools.locator(':scope > summary').tap();page.keyboard.press('Escape');assert not tools.evaluate('(e)=>e.open')
 assert not errors,errors
 print('PASS: touch selection, edge evidence, focus, zoom, drag, dates, timeline, play/pause, outside-tap and Escape dismissal, no horizontal overflow')
 b.close()
