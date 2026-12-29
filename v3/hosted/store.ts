export async function archive(request:Request,db:D1Database){
 const url=new URL(request.url),uid=request.headers.get("oai-authenticated-user-id");
 const send=(a:unknown,status=200)=>Response.json(a,{status,headers:{"Cache-Control":"private, no-store"}});
 if(!uid)return send({error:"Sign in to save or open private studies."},401);
 if(!db)return send({error:"Storage unavailable."},503);
 if(request.method==="GET"){
  const id=url.searchParams.get("id");
  if(id){
   const row=await db.prepare("SELECT payload FROM studio_snapshots WHERE id=? AND owner=?").bind(id,uid).first<{payload:string}>();
   return row?send(JSON.parse(row.payload)):send({error:"No saved version found."},404);
  }
  const offset=Math.max(0,parseInt(url.searchParams.get("offset")||"0")||0);
  return send((await db.prepare("SELECT id,title,created FROM studio_snapshots WHERE owner=? ORDER BY created DESC,id DESC LIMIT 21 OFFSET ?").bind(uid,offset).all()).results);
 }
 if(request.method!=="POST"||request.headers.get("origin")!==url.origin||!request.headers.get("content-type")?.startsWith("application/json"))return send({error:"Invalid request."},403);
 const raw=await request.text();
 if(new TextEncoder().encode(raw).length>1400000)return send({error:"This study is too large. Export a local copy."},413);
 let body;
 try{body=JSON.parse(raw)}catch{return send({error:"Invalid JSON."},400)}
 if(!body?.data?.rooms?.['First sketch']||typeof body.title!=="string"||!body.title.trim()||body.title.length>80)return send({error:"Name this version first."},400);
 const id=crypto.randomUUID();
 await db.prepare("INSERT INTO studio_snapshots(id,owner,created,title,payload) VALUES(?,?,?,?,?)").bind(id,uid,Date.now(),body.title.trim(),JSON.stringify(body.data)).run();
 return send({id},201);
}
