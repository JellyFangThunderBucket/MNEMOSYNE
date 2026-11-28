(function(root){
'use strict';
// Only inspect visible conversation links in the signed-in page's navigation.
// Never fetch message bodies, click links, or infer IDs from unrelated URLs.
function discover(doc,origin='https://chatgpt.com'){
 const found=new Map();
 for(const a of doc.querySelectorAll('nav a[href], aside a[href], [role="navigation"] a[href], #stage-slideover-sidebar a[href], #stage-sidebar a[href]')){
  let u;try{u=new URL(a.getAttribute('href'),origin);}catch{continue;}
  if(u.origin!==origin)continue;
  const id=u.pathname.match(/(?:^|\/)c\/([a-zA-Z0-9_-]{1,150})\/?$/)?.[1];if(!id)continue;
  const title=(a.innerText||a.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ').slice(0,500);
  if(title&&title!==id)found.set(id,{id,title});
 }
 return [...found.values()];
}
const api={discover};if(typeof module!=='undefined')module.exports=api;else root.MSidebar=api;
})(globalThis);
