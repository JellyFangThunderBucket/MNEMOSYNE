"""Network-free real browser test of inspector rendering; no account or extension required."""
from pathlib import Path
from playwright.sync_api import sync_playwright
src=Path(__file__).resolve().parents[1]/'extension'/'inspector.js'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844}); errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<main id="target"></main>')
    page.add_script_tag(content=src.read_text())
    fixture='  <script>window.executed=true</script>\n<box gap={3}>🐕</box>\n'+('const n=42;\n'*1800)+' tail  '
    page.evaluate('''s=>{window.fixture=s;window.ms=[{id:'a',author:{role:'user'},content:{parts:[s]},metadata:{test:{count:42}}},{id:'b',author:{role:'assistant'},content:{parts:[{asset_pointer:'asset://one'}]}}];window.view=MI.render(document.querySelector('#target'),{title:'Fixture',mapping:{}},ms,()=>'',{});}''',fixture)
    assert page.locator('.inspector-message').count()==2
    page.locator('.inspector-message > summary').first.click()
    page.locator('.source').first.wait_for()
    assert page.locator('.source').first.text_content()==fixture[:16000] or page.locator('.source').first.text_content()==page.evaluate('fixture.slice(0,16000)')
    page.locator('.source-wrap .more-source').first.click()
    assert page.locator('.source').first.text_content()==fixture
    assert not page.evaluate('Boolean(window.executed)')
    assert page.locator('.source script').count()==0
    page.locator('.inspector-message').first.locator('summary').filter(has_text='metadata:').click()
    page.locator('.json-children').first.wait_for()
    page.evaluate('view.expand(false)');assert page.locator('.inspector-message[open]').count()==0
    page.evaluate("MI.render(document.querySelector('#target'),{},ms,()=>'',{q:'window.executed',role:'user'})")
    assert page.locator('.inspector-message').count()==1
    # Recursive expansion must include lazy descendants and root metadata.
    page.evaluate("""()=>{window.view=MI.render(document.querySelector('#target'),{title:'Fixture',extra:{nested:{key:1}}},ms,()=>'',{});window.result=view.expand(true);}""")
    assert not page.evaluate('result.limited')
    assert page.locator('#target details:not([open])').count()==0
    assert page.locator('.json-leaf').filter(has_text='count: 42').count()==1
    page.evaluate('view.expand(false)')
    assert page.locator('#target details[open]').count()==0
    page.evaluate('view.expand(true)')
    assert page.locator('#target details:not([open])').count()==0
    # No automatic loading of additional message or field pages.
    page.evaluate("""()=>{const many=Array.from({length:61},(_,i)=>({id:String(i),author:{role:'user'},content:{parts:['x']},metadata:{deep:{child:{a:1}}}}));const extra=Object.fromEntries(Array.from({length:101},(_,i)=>['field'+i,{x:i}]));window.view=MI.render(document.querySelector('#target'),{extra},many,()=>'',{});window.result=view.expand(true);}""")
    assert page.evaluate('result.limited')
    assert page.locator('.inspector-message').count()==60
    for _ in range(10):
        if not page.evaluate('result.limited'): break
        page.evaluate('result=view.expand(true)')
    assert not page.evaluate('result.limited')
    assert page.locator('#target details:not([open])').count()==0
    assert page.locator('.json-leaf').filter(has_text='field100').count()==0
    assert page.locator('.more-source').filter(has_text='Show more messages').is_visible()
    assert page.locator('.more-source').filter(has_text='Show more fields').filter(visible=True).count()>=1
    page.evaluate('view.expand(false)')
    assert page.locator('#target details[open]').count()==0
    assert not errors,errors
    print('PASS: real DOM, literal source, lazy disclosure, long source, no captured-script execution, role/source filter')
    b.close()
