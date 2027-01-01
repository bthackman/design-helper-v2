const fs=require('node:fs'),assert=require('node:assert/strict');
const compare=new Function(fs.readFileSync(__dirname+'/compare06.js','utf8')+';return compareBay')();
const a={uid:'window-1',typeId:'type-1',revision:'R2',level:'Main',finish:'Cedar',frame:'Revit internal',units:'mm',width:1800,height:1500,sill:750,x:0,y:0,z:750};
const b={...a,source:'Revit'};
assert.match(compare(a,b),/Fields agree/);
assert.match(compare(a,null),/Unverified/);
for(const key of Object.keys(a)){
 const c={...b};delete c[key];assert.match(compare(a,c),/Unverified/);
 const value=typeof b[key]==='string'?'old':b[key]+150;
 assert.match(compare(a,{...b,[key]:value}),/Unverified/);
}
assert.match(compare(a,{...b,sill:900}),/\+150 mm/);
assert.match(compare(a,{...b,source:'Example'}),/Simulation only/);
console.log('Bay comparison checks passed');
