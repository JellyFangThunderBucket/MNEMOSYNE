(function(root){
'use strict';
// Ignore case, accents and apostrophes; other punctuation separates words.
const fold=s=>String(s??'').normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().replace(/['‘’‛ʼ＇]/gu,'');
const norm=s=>fold(s).replace(/[^\p{L}\p{N}\p{S}]+/gu,' ').trim();
function parse(q){return (String(q).replace(/[“”„‟]/g,'"').match(/-?(?:"[^"]*"|[^\s"]+)|\S+/g)||[]).flatMap(t=>{const negative=t.startsWith('-')&&t.length>1;const raw=negative?t.slice(1):t;const phrase=raw.startsWith('"')&&raw.endsWith('"');const text=norm(phrase?raw.slice(1,-1):raw);return text?[{negative,text}]:[];});}
// Map normalized characters back to original offsets for faithful excerpts.
function normalizedOffsets(text){let value='',offsets=[],ends=[],i=0;for(const char of text){const next=i+char.length;for(const c of fold(char)){const out=/[\p{L}\p{N}\p{S}]/u.test(c)?c:' ';if(out===' '&&(!value||value.endsWith(' ')))continue;value+=out;for(let j=0;j<out.length;j++){offsets.push(i);ends.push(next);}}i=next;}return {value:value.trimEnd(),offsets,ends};}
// Code mode uses literal substring search (case-insensitive, punctuation preserved).
function codeMatches(row,q='',language=''){const needle=String(q).trim().toLowerCase();return (row.codeBlocks||[]).filter(b=>(!language||b.language===language)&&(!needle||b.text.toLowerCase().includes(needle)));}
function codeSnippet(row,q,language){const b=codeMatches(row,q,language)[0];if(!b)return '';const needle=String(q).trim().toLowerCase(),i=needle?b.text.toLowerCase().indexOf(needle):0,start=Math.max(0,i-45),end=Math.min(b.text.length,i+needle.length+110);return '['+b.language+'] '+(start?'…':'')+b.text.slice(start,end)+(end<b.text.length?'…':'');}
// Accept typed ISO or US dates; validate calendar dates, not just syntax.
function parseDate(s){s=String(s||'').trim();if(!s)return '';let y,m,d;let a=s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})$/);if(a){[,y,m,d]=a;}else if(a=s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})$/)){[,m,d,y]=a;}else return null;const iso=y+'-'+m.padStart(2,'0')+'-'+d.padStart(2,'0'),t=new Date(iso+'T00:00:00Z');return Number.isFinite(+t)&&t.toISOString().slice(0,10)===iso?iso:null;}
function dateRange(from,to){const a=parseDate(from),b=parseDate(to);return {from:a,to:b,error:a===null||b===null?'Use YYYY-MM-DD or M/D/YYYY.':a&&b&&a>b?'Start date must precede end date.':''};}
function selectFirst(rows,limit,force=false){return rows.filter(r=>!r.saved||force).slice(0,limit).map(r=>r.id);}
function match(row,q,scope='all'){
 const title=norm(row.title),project=norm(row.project),body=scope==='title'?'':norm(row.search),tokens=typeof q==='string'?parse(q):q;
 let score=0;for(const t of tokens){const a=title.includes(t.text),b=project.includes(t.text),c=body.includes(t.text),hit=a||b||c;if(t.negative?hit:!hit)return null;if(!t.negative)score+=(a?12:0)+(b?5:0)+(c?2:0);}
 const pos=tokens.filter(t=>!t.negative);if(pos.length&&title===pos.map(t=>t.text).join(' '))score+=30;
 return score;
}
function snippet(row,q){const text=String(row.search||'');if(!text)return '';const normalized=norm(text);const term=(typeof q==='string'?parse(q):q).find(t=>!t.negative&&normalized.includes(t.text));if(!term)return '';const map=normalizedOffsets(text),i=map.value.indexOf(term.text);if(i<0)return '';const start=Math.max(0,map.offsets[i]-48),end=Math.min(text.length,map.ends[i+term.text.length-1]+95);return (start?'…':'')+text.slice(start,end).replace(/\s+/g,' ')+(end<text.length?'…':'');}
function merge(saved,catalog,queue){const m=new Map();for(const r of [...queue,...catalog]){const x=r.meta||{};m.set(r.id,{id:r.id,title:x.title||'Untitled',updated:stamp(x.update_time),created:stamp(x.create_time),project:x.project||'',archived:Boolean(x.archived??x.is_archived),pinned:Boolean(x.pinned??x.is_pinned),mode:'',search:'',saved:false});}for(const s of saved){const c=m.get(s.id);m.set(s.id,{...s,title:c?.title&&c.title!=='Untitled'?c.title:s.title,updated:c?.updated||s.updated,created:c?.created||s.created,project:c?.project||s.project,archived:c?c.archived:s.archived,pinned:c?.pinned||s.pinned||false,saved:true});}return [...m.values()];}
function stamp(t){if(t==null||t==='')return '';const d=new Date(typeof t==='number'?(t<1e12?t*1000:t):t);return isNaN(d)?'':d.toISOString();}
function filter(rows,opts={}){const range=dateRange(opts.from,opts.to);if(range.error)return [];const tokens=parse(opts.q||''),code=opts.scope==='code';return rows.map(row=>({row,score:code?(row.saved?(codeMatches(row,opts.q,opts.language).length||null):null):match(row,tokens,opts.scope)})).filter(({row:r,score})=>{const day=String((opts.dateBasis==='created'?r.created:r.updated)||'').slice(0,10);return score!==null&&(!opts.state||(opts.state==='saved'?r.saved:!r.saved))&&(!opts.project||r.project===opts.project)&&(!opts.mode||r.mode===opts.mode)&&(!opts.archived||r.archived)&&(!range.from&&!range.to||Boolean(day)&&(!range.from||day>=range.from)&&(!range.to||day<=range.to));}).sort((a,b)=>{const x=a.row,y=b.row;return opts.sort==='oldest'?x.updated.localeCompare(y.updated):opts.sort==='title'?x.title.localeCompare(y.title):opts.sort==='relevance'&&(tokens.length||code)?(b.score-a.score||y.updated.localeCompare(x.updated)):y.updated.localeCompare(x.updated);}).map(x=>x.row);}
function approved(queue){return queue.filter(r=>r.approved===true);}
const api={codeMatches,codeSnippet,parseDate,dateRange,selectFirst,parse,match,snippet,merge,filter,approved};if(typeof module!=='undefined')module.exports=api;else root.MS=api;
})(globalThis);
