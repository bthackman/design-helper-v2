const fs=require('fs'),assert=require('node:assert/strict');
const html=fs.readFileSync('../studio.html','utf8');
const part=(a,b)=>html.slice(html.indexOf(a),html.indexOf(b,html.indexOf(a)));
const {sampleExchange,exchangeCheck,rehearse}=new Function(part('function rehearse(request','function taskPanel(root)')+';return {sampleExchange,exchangeCheck,rehearse}')();
const compare=new Function(part('function compareBay(a,b)','(()=>{')+';return compareBay')();
const a=sampleExchange(),copy=()=>structuredClone(a);
assert.deepEqual(exchangeCheck(a,copy()),[]);
for(const [name,edit] of Object.entries({
 'shifted origin':b=>b.controls[0][0]+=50,
 'rotated frame':b=>b.controls=[[0,0,0],[0,6000,0],[-4000,0,0]],
 'mirrored link':b=>b.controls[1][0]*=-1,
 'third control':b=>b.controls[2][2]+=20,
 'stale revision':b=>b.revision='01',
 'material':b=>delete b.objects[0].finish,
 'wrong level':b=>b.objects[0].levelId='L02',
 'duplicate':b=>b.objects.push(b.objects[0]),
 'sill':b=>b.objects[0].sill+=150,
 'wrong model':b=>b.model='Different',
 'no uid':b=>b.objects[0].uid='',
 'missing instance':b=>b.objects=[]
})){
 const b=copy();edit(b);const issues=exchangeCheck(a,b);assert(issues.length,name);console.log(name,issues.join(' / '))
}
assert(exchangeCheck(a,null).length);
let ft=copy();ft.units='ft';ft.controls=ft.controls.map(p=>p.map(n=>n/304.8));
for(const k of Object.keys(ft.objects[0]))if(typeof ft.objects[0][k]==='number')ft.objects[0][k]/=304.8;
assert.deepEqual(exchangeCheck(a,ft),[]);
let multi=copy();multi.objects.push({...multi.objects[0],id:'W02',uid:'sample-2',x:5100});
let first=rehearse(multi);assert.equal(first.changes.length,2);assert.deepEqual(rehearse(multi,first.after).changes,[]);
assert.deepEqual(rehearse(multi,[],'W02').after,[]);
let x={...a.objects[0],level:'Level',revision:'P1',frame:'Revit internal',units:'mm'};
assert.match(compare(x,{...x,source:'Example',sill:950}),/\+150 mm/);
assert.match(compare(x,null),/Unverified/);
const tools=new Function('const text=x=>String(x??"").trim();'+part('function dependencies(row)','function timing(story)')+';return {assess,drill}')();
const d=tools.drill();assert.deepEqual(d.map(l=>l.length),[3,2,1,0]);
const items=['A','B','C','D'].map(id=>({label:id,id,file:id+'.pdf',hash:id,revision:'P2',owner:'Test'}));
items[1].depends='A';items[1].basedOn={A:'A'};items[2].depends='B';items[2].basedOn={B:'B'};
let inventory=items.map(i=>({name:i.file,hash:i.hash,size:20}));
const check=()=>tools.assess(items,inventory,'P2');
assert(check().matched);inventory[0].hash='revised';assert.deepEqual(check().rows.map(r=>!!r.reasons.length),[true,true,true,false]);
items[0].file=inventory[0].name='renamed.pdf';assert(!check().matched);
items[0].depends='C';assert(check().errors.some(e=>e.includes('Cycle')));
console.log('PASS controls, imperial conversion, duplicate IDs, repeat, rollback, opening, dependency propagation and recovery');
