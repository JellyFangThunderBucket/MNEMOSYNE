"""Real browser test of theme switching, system mode and local preference persistence."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re
ext=Path(__file__).resolve().parents[1]/'extension'
html=re.sub(r'<script[^>]*></script>','',(ext/'archive.html').read_text()).replace('<link rel="stylesheet" href="archive.css">','').replace('<link rel="stylesheet" href="themes.css">','').replace('<link rel="stylesheet" href="atlas.css">','')
# No network needed. Opaque-origin browser harness uses a test storage shim.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844},color_scheme='light');errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 def load():
  page.set_content(html);page.evaluate("()=>{window.__themeStore=window.__themeStore||new Map();Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>window.__themeStore.get(k)||null,setItem:(k,v)=>window.__themeStore.set(k,v)}})}");page.add_style_tag(content=(ext/'archive.css').read_text());page.add_style_tag(content=(ext/'themes.css').read_text());page.add_script_tag(content=(ext/'theme.js').read_text())
 load();sel=page.locator('#themeSelect');assert sel.input_value()=='system';assert page.locator('html').get_attribute('data-theme')=='light'
 light=page.locator('body').evaluate('(e)=>getComputedStyle(e).backgroundColor');assert light=='rgb(242, 243, 246)'
 sel.select_option('dark');assert page.locator('html').get_attribute('data-theme')=='dark';assert page.locator('body').evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(25, 27, 32)'
 load();assert sel.input_value()=='dark';assert page.locator('html').get_attribute('data-theme')=='dark'
 sel.select_option('light');page.emulate_media(color_scheme='dark');assert page.locator('html').get_attribute('data-theme')=='light'
 sel.select_option('system');assert page.locator('html').get_attribute('data-theme')=='dark';page.emulate_media(color_scheme='light');page.wait_for_function("document.documentElement.dataset.theme==='light'")
 assert page.evaluate('document.documentElement.scrollWidth===innerWidth');assert page.locator('#themeSelect').is_visible()
 # Contrast across the actual palette for both source and regular foregrounds.
 def ratio(a,b):
  def lum(c):
   x=[int(c[i:i+2],16)/255 for i in (1,3,5)];return sum(v*w for v,w in zip([v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in x],[.2126,.7152,.0722]))
  x,y=sorted([lum(a),lum(b)]);return (y+.05)/(x+.05)
 for theme in ('light','dark'):
  sel.select_option(theme)
  values=page.evaluate("()=>Object.fromEntries(['text','muted','accent','tag','key','string','number','keyword','markup','punct','comment','source','panel','surface','on-accent','accent-top','accent-bottom','add-text','add-bg','del-text','del-bg'].map(k=>[k,getComputedStyle(document.documentElement).getPropertyValue('--'+k).trim()]))")
  for k in ['tag','key','string','number','keyword','markup','punct','comment']:
   assert ratio(values[k],values['source'])>=4.5,(theme,k,ratio(values[k],values['source']))
  for k in ['text','muted','accent']:
   for bg in ['panel','surface']:assert ratio(values[k],values[bg])>=4.5,(theme,k,bg)
  for bg in ['accent-top','accent-bottom']:assert ratio(values['on-accent'],values[bg])>=4.5,(theme,bg)
  for kind in ['add','del']:assert ratio(values[kind+'-text'],values[kind+'-bg'])>=4.5
 assert not errors,errors
 print('PASS: dark/light/system switch, preference reinitialization (storage shim), system change, narrow viewport, palette contrast')
 b.close()
