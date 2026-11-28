const DB=(()=>{
 let dbPromise;
 const req=r=>new Promise((ok,no)=>{r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error);});
 function open(){return dbPromise??=new Promise((ok,no)=>{const r=indexedDB.open('mnemosyne',2);r.onupgradeneeded=()=>{const d=r.result;for(const name of ['records','summaries','queue','versions','settings','catalog']){if(d.objectStoreNames.contains(name))continue;const s=d.createObjectStore(name,{keyPath:'key'});if(name!=='settings')s.createIndex('account','account');}};r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error);});}
 async function transaction(names,fn){const d=await open(),t=d.transaction(names,'readwrite');const done=new Promise((ok,no)=>{t.oncomplete=ok;t.onabort=t.onerror=()=>no(t.error||Error('Database transaction failed'));});try{await fn(t);await done;}catch(e){try{t.abort();}catch{}await done.catch(()=>{});throw e;}}
 async function get(store,key){const d=await open();return req(d.transaction(store).objectStore(store).get(key));}
 async function all(store,account){const d=await open(),s=d.transaction(store).objectStore(store);return req(account?s.index('account').getAll(account):s.getAll());}
 async function put(store,val){return transaction([store],t=>req(t.objectStore(store).put(val)));}
 const key=(a,id)=>a+'|'+id;
 async function save(account,raw,meta,captured){const s=MN.summary(raw,meta);if(!s.id)throw Error('Missing conversation ID');const k=key(account,s.id),old=await get('records',k);const record={key:k,account,id:s.id,raw,meta,captured:captured||new Date().toISOString()};await transaction(['records','summaries','versions','queue'],async t=>{if(old&&JSON.stringify(old.raw)!==JSON.stringify(raw)){await req(t.objectStore('versions').put({...old,key:k+'|'+old.captured}));}await req(t.objectStore('records').put(record));await req(t.objectStore('summaries').put({...s,key:k,account,captured:record.captured,sourceUpdated:meta.update_time??null}));await req(t.objectStore('queue').delete(k));});return s;}
 async function putMany(store,rows){return transaction([store],async t=>{for(const row of rows)await req(t.objectStore(store).put(row));});}
 async function removeMany(store,keys){return transaction([store],async t=>{for(const key of keys)await req(t.objectStore(store).delete(key));});}
 return {get,all,put,putMany,removeMany,save,key};
})();
