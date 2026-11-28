"""Network-free Chromium regression tests for selection, dates and code mode."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re
ext=Path(__file__).resolve().parents[1]/'extension'
html=re.sub(r'<script[^>]*></script>','',(ext/'archive.html').read_text()).replace('<link rel="stylesheet" href="archive.css">','').replace('<link rel="stylesheet" href="themes.css">','').replace('<link rel="stylesheet" href="atlas.css">','')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844}); errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(html);page.add_style_tag(content=(ext/'archive.css').read_text());page.add_style_tag(content=(ext/'themes.css').read_text())
    for script in ['core.js','search.js','inspector.js','advanced.js','atlas.js']:page.add_script_tag(content=(ext/script).read_text())
    page.add_script_tag(content='''const fixture={id:'one',title:'Code fixture',update_time:'2026-11-01',create_time:'2026-07-10',current_node:'a',mapping:{a:{id:'a',parent:null,children:[],message:{id:'a',author:{role:'user'},content:{parts:['```bash\\nffmpeg -i x.wav x.mp4\\n```']}}}}};const oldSummary=MN.summary(fixture);delete oldSummary.codeBlocks;const DB={key:(a,id)=>a+'|'+id,all:async(store)=>store==='settings'?[{key:'account:fixture',account:'fixture',label:'Fixture'}]:store==='summaries'?[oldSummary]:store==='catalog'?Array.from({length:250},(_,i)=>({id:'row'+i,meta:{title:'Catalog item '+i,update_time:'2026-11-01',create_time:i===0?'2026-09-04':'2026-09-05'}})):[],get:async()=>({id:'one',raw:fixture,meta:{}})};''')
    page.add_script_tag(content=(ext/'archive.js').read_text());page.wait_for_function("document.querySelector('#resultCount').textContent.includes('251 MATCHES')")
    page.evaluate("connected='fixture';busy(false)")
    assert not page.locator('#projectFilter').is_visible() and not page.locator('#accountFilter').is_visible()
    page.locator('#limit').select_option('250');page.locator('#selectMatches').click();assert '250' in page.locator('#downloadSelected').inner_text() and not page.locator('#pickedCount').is_visible()
    page.locator('#next').click();page.locator('#list input').first.uncheck();page.locator('#list input').nth(1).uncheck();assert '248' in page.locator('#downloadSelected').inner_text()
    page.locator('#limit').select_option('10');assert page.locator('#downloadSelected').is_disabled();assert 'exceeds 10' in page.locator('#pickedCount').inner_text()
    page.locator('#clearSelection').click();assert page.locator('#downloadSelected').inner_text()=='Download selected (0)';assert page.locator('#list input:checked').count()==0
    page.locator('#prev').click();assert page.locator('#list input:checked').count()==0
    page.locator('#selectMatches').click();assert page.locator('#downloadSelected').inner_text()=='Download selected (10)';page.locator('#clearSelection').click()
    page.locator('details').filter(has=page.locator('#dateBasis')).locator('summary').click()
    page.locator('#dateBasis').select_option('created');page.locator('#from').fill('7/10/2026');page.locator('#to').fill('9/4/2026');assert '2 MATCHES' in page.locator('#resultCount').inner_text()
    page.locator('#to').fill('7/9/2026');assert 'Start date' in page.locator('#dateError').inner_text();assert '0 MATCHES' in page.locator('#resultCount').inner_text()
    page.locator('#clearDates').click();assert '251 MATCHES' in page.locator('#resultCount').inner_text()
    page.locator('#scope').select_option('code');assert not page.locator('#languageFilter').is_visible();page.locator('#search').fill('ffmpeg -i');assert '1 MATCHES' in page.locator('#resultCount').inner_text();assert 'ffmpeg -i' in page.locator('.code-excerpt').inner_text();page.locator('#search').fill('ffmpeg --i');assert '0 MATCHES' in page.locator('#resultCount').inner_text()
    assert not errors,errors
    print('PASS: 248 cross-page selections cleared globally, batch replacement, hidden redundant filters, inclusive typed dates, invalid date feedback, local legacy code indexing and literal language-filtered search')
    b.close()
