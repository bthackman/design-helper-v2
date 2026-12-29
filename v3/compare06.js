function compareBay(a,b){
 const issues=[];
 if(!b||b.error||!['Revit','Example'].includes(b.source))return 'Unverified · '+(b?.error||'Use the JSON from the Revit node.');
 for(const key of ['uid','typeId','revision','level','finish','frame','units']){
  if(typeof a[key]!=='string'||!a[key].trim()||a[key]!==b[key])issues.push(key+' · expected '+(a[key]||'missing')+', received '+(b[key]??'missing'));
 }
 for(const key of ['width','height','sill','x','y','z']){
  const x=a[key],y=b[key];
  if(!Number.isFinite(x)||!Number.isFinite(y)||(['width','height'].includes(key)&&Math.min(x,y)<=0))issues.push(key+' · missing or invalid dimension');
  else if(Math.abs(y-x)>1)issues.push(key+' · '+x+' → '+y+' mm ('+(y>x?'+':'')+Number((y-x).toFixed(3))+' mm)');
 }
 const sample=b.source==='Example'||a.uid==='Example window'||a.typeId==='Example type';
 return (sample?'Simulation only · ':'')+(issues.length?'Unverified\n'+issues.join('\n'):sample?'Sample matches':'Fields agree within 1 mm. Verify the opening and finish in Revit before repeating.');
}
