/* Local appearance preferences only; no archive or network operations. */
(()=>{
  const key='mnemosyne.appearance.v1';
  const valid=v=>['system','light','dark'].includes(v);
  const media=window.matchMedia('(prefers-color-scheme: dark)');
  let preference='system';
  try{const saved=localStorage.getItem(key);if(valid(saved))preference=saved;}catch{}
  function apply(){
    document.documentElement.dataset.theme=preference==='system'?(media.matches?'dark':'light'):preference;
    const select=document.getElementById('themeSelect');if(select)select.value=preference;
  }
  function set(value){if(!valid(value))return;preference=value;try{localStorage.setItem(key,value);}catch{}apply();}
  apply();
  if(media.addEventListener)media.addEventListener('change',apply);else if(media.addListener)media.addListener(apply);
  function init(){const select=document.getElementById('themeSelect');if(select){select.value=preference;select.addEventListener('change',()=>set(select.value));}}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
  window.addEventListener('storage',e=>{if(e.key===key){preference=valid(e.newValue)?e.newValue:'system';apply();}});
})();
