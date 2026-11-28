from pathlib import Path
from playwright.sync_api import sync_playwright
import re
ext=Path(__file__).resolve().parents[1]/'extension'
html=re.sub(r'<script[^>]*></script>|<link rel="stylesheet"[^>]*>','',(ext/'archive.html').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for mode in ('online','offline','disabled','different'):
  page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(html)
  for script in ['core.js','search.js','inspector.js','advanced.js']:page.add_script_tag(content=(ext/script).read_text())
  page.add_script_tag(content='''const calls=[];let tabsPresent=true;let removed;let sessionAccount='fixture';let pref=null;const store=new Map();const DB={key:(a,id)=>a+'|'+id,all:async(s)=>s==='settings'?[{key:'account:fixture',account:'fixture',label:'Fixture'},...store.values()].filter(x=>x.key.startsWith('account:')).filter((x,i,a)=>a.findIndex(y=>y.key===x.key)===i):s==='catalog'?[{id:'a',meta:{title:'Local title'}}]:[],get:async()=>null,put:async(s,v)=>store.set(v.key,v),putMany:async()=>{}};Object.defineProperty(window,'localStorage',{value:{getItem:()=>pref,setItem:(k,v)=>pref=v},configurable:true});window.chrome={tabs:{query:async()=>{calls.push('query');return tabsPresent?[{id:7}]:[]},sendMessage:async(id,m)=>{calls.push(m.op);return {ok:true,data:{account:sessionAccount,projects:[],visibleChats:[]}}},onRemoved:{addListener:f=>removed=f}}};''')
  if mode=='offline':page.evaluate('tabsPresent=false')
  if mode=='disabled':page.evaluate("pref='off'")
  if mode=='different':page.evaluate("sessionAccount='other'")
  page.add_script_tag(content=(ext/'archive.js').read_text())
  page.wait_for_function("document.querySelector('#resultCount').textContent.includes('1 MATCHES')")
  page.wait_for_function('!connecting');page.wait_for_timeout(150)
  if mode=='online':
   assert page.evaluate("connected==='fixture' && calls.join(',')==='query,connect'")
   assert not page.locator('#sync').is_disabled()
   page.evaluate('removed(7);lastConnectAttempt=0;window.dispatchEvent(new Event("focus"))')
   page.wait_for_function("connected==='fixture' && !connecting")
   assert page.evaluate("calls.join(',')==='query,connect,query,connect'")
  elif mode=='offline':
   assert page.evaluate("connected===null && calls.join(',')==='query'")
   assert 'Local title' in page.locator('#list').inner_text()
   page.evaluate('tabsPresent=true;lastConnectAttempt=0;window.dispatchEvent(new Event("focus"))')
   page.wait_for_function("connected==='fixture' && !connecting")
  elif mode=='disabled':
   assert page.evaluate('calls.length===0 && !autoConnect')
   page.locator('#connect').click();page.wait_for_function("connected==='fixture' && !connecting")
  else:
   assert page.evaluate("connected==='other' && account==='fixture' && calls.join(',')==='query,connect'")
   page.locator('#connect').click();page.wait_for_function("account==='other' && !connecting")
  assert page.evaluate("calls.every(x=>['query','connect'].includes(x))")
  assert not errors,errors
  print('PASS:',mode);page.close()
 b.close()
