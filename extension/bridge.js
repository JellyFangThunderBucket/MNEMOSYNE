// All authenticated requests are read-only and same-origin. No tokens leave this script.
(() => {
  let auth = null, lastAuth=0;
  const hash = async s => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s))),x=>x.toString(16).padStart(2,'0')).join('');
  async function get(path, token) {
    const r = await fetch(path,{method:'GET',credentials:'same-origin',cache:'no-store',redirect:'error',headers:token?{Authorization:'Bearer '+token}:{},signal:AbortSignal.timeout(45000)});
    if(!r.ok){const e=new Error('HTTP '+r.status);e.status=r.status;e.retryAfter=r.headers.get('Retry-After');throw e;}
    if(!(r.headers.get('content-type')||'').includes('json')) throw Error('Expected JSON; sign in or refresh ChatGPT.');
    return r.json();
  }
  async function session(force=false){
    if(!force && auth && Date.now()-lastAuth<30000) return auth;
    const s=await get('/api/auth/session'); const id=s.user?.id||s.user?.email;
    if(!id || !s.accessToken) throw Error('No signed-in ChatGPT session.');
    auth={token:s.accessToken,account:await hash(String(id)+'|'+String(s.account?.id||''))};lastAuth=Date.now();return auth;
  }
  const projects=new Map();
  function scan(){for(const a of document.querySelectorAll('a[href*="/g/g-p-"]')){const id=a.getAttribute('href')?.match(/\/g\/(g-p-[a-zA-Z0-9]+)/)?.[1];if(id) projects.set(id,(a.innerText||a.getAttribute('aria-label')||id).trim().slice(0,200));}}
  scan(); const observer=new MutationObserver(scan);observer.observe(document.body,{childList:true,subtree:true});
  const safeId=s=>{if(typeof s!=='string'||!/^[a-zA-Z0-9_-]{1,150}$/.test(s))throw Error('Invalid ID');return s;};
  async function handle(m){
    if(m.op==='connect'){projects.clear();scan(); const a=await session(true);return {account:a.account,visibleChats:MSidebar.discover(document,location.origin),projects:[...projects].map(([id,name])=>({id,name})),current:location.pathname.match(/\/c\/([a-zA-Z0-9_-]+)/)?.[1]||null};}
    const a=await session(true);if(a.account!==m.account)throw Error('Account changed. Reconnect before syncing.');
    let path; const q=new URLSearchParams();
    switch(m.op){
      case 'search': if(typeof m.query!=='string'||!m.query.trim()||m.query.length>500)throw Error('Invalid search query');q.set('query',m.query);if(m.cursor!=null)q.set('cursor',String(m.cursor));path='/backend-api/conversations/search?'+q;break;
      case 'list':
        q.set('limit','50');q.set('order','updated');q.set('is_archived',String(Boolean(m.archived)));if(m.cursor!=null)q.set('cursor',String(m.cursor));else q.set('offset',String(m.offset||0));path='/backend-api/conversations?'+q;break;
      case 'project': q.set('cursor',String(m.cursor??'0'));path='/backend-api/gizmos/'+safeId(m.id)+'/conversations?'+q;break;
      case 'tree': path='/backend-api/conversation/'+safeId(m.id);break;
      case 'flat': q.set('num_turns','100');if(m.before)q.set('before',String(m.before));path='/backend-api/conversations/'+safeId(m.id)+'?'+q;break;
      default:throw Error('Unknown operation');
    }
    return get(path,a.token);
  }
  chrome.runtime.onMessage.addListener((m,sender,reply)=>{
    if(sender.id!==chrome.runtime.id||!sender.url?.startsWith(chrome.runtime.getURL('archive.html'))||m?.namespace!=='mnemosyne')return false;
    handle(m).then(data=>reply({ok:true,data}),e=>reply({ok:false,error:e.message,status:e.status||0,retryAfter:e.retryAfter||null}));return true;
  });
})();
