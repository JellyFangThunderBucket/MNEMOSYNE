const test=require('node:test'),assert=require('node:assert/strict'),S=require('../extension/search.js');
const saved=[{id:'1',title:'Song response',project:'Music',search:'theology and grace alone',updated:'2026-11-01',created:'',archived:false,count:3,mode:'tree'}];
const queue=[{id:'2',meta:{title:'Systematic Theology',update_time:'2026-11-04'}},{id:'3',approved:true,meta:{title:'Theology of music',update_time:'2026-11-05'}}];
const catalog=[{id:'4',meta:{title:'Café theology',project:'Study',update_time:'2026-11-02'}}];
const rows=S.merge(saved,catalog,queue);
const ids=o=>S.filter(rows,o).map(r=>r.id);
test('legacy pending rows are visible but not approved',()=>{assert.deepEqual(S.approved(queue).map(x=>x.id),['3']);assert.equal(rows.length,4);assert.equal(rows.find(r=>r.id==='2').saved,false)});
test('title and body search with relevance and availability',()=>{assert.equal(ids({q:'theology',sort:'relevance'}).length,4);assert.deepEqual(ids({q:'theology',state:'saved'}),['1']);assert.deepEqual(ids({q:'theology',scope:'title'}),['3','2','4']);});
test('quoted phrases and negation',()=>{assert.deepEqual(ids({q:'"grace alone"'}),['1']);assert.deepEqual(ids({q:'theology -music'}),['2','4']);assert.deepEqual(ids({q:'"systematic theology"'}),['2']);});
test('accent folding, date filters and snippets',()=>{assert.deepEqual(ids({q:'cafe'}),['4']);assert.deepEqual(ids({q:'theology',from:'2026-11-02',to:'2026-11-04'}),['2','4']);assert.match(S.snippet(saved[0],'"grace alone"'),/grace alone/);});
test('catalog cannot overwrite saved text or saved status',()=>{const x=S.merge(saved,[{id:'1',meta:{title:'Updated song',update_time:'2026-11-09'}}],[])[0];assert.equal(x.title,'Updated song');assert.equal(x.search,saved[0].search);assert.equal(x.saved,true);});
test('saved bodies are never assumed for metadata-only entries',()=>{assert.deepEqual(ids({q:'grace'}),['1']);assert.deepEqual(ids({q:'grace',state:'unsaved'}),[]);});

test('regression: Gods need for Humans matches the actual pinned title',()=>{for(const title of ["God's Need for Humans","God’s Need for Humans","GODʼS NEED FOR HUMANS"]){const row={title,search:''};for(const q of ['Gods need for Humans',"god's need for humans",'"GODS NEED FOR HUMANS"','“God’s Need for Humans”','gods need, for humans!'])assert.notEqual(S.match(row,q),null,q);}});
test('punctuation is ignored without merging separate words; negation still works',()=>{const row={title:'Grace—alone: a study',search:'God’s mercy'};assert.notEqual(S.match(row,'"grace alone"'),null);assert.notEqual(S.match(row,'grace, study!'),null);assert.equal(S.match(row,'grace -mercy'),null);assert.equal(S.match(row,'grace -"gods mercy"'),null);});
test('snippets preserve original punctuation and offsets',()=>{const row={title:'test',search:'Éléments — '+('God’s mercy. '.repeat(30))+'The final phrase is God’s Need for Humans.'};assert.match(S.snippet(row,'"gods need for humans"'),/God’s Need for Humans/);});
