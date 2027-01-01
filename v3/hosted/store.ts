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
  // Images are stored once per owner under the SHA-256 of their text. Versions hold only references.
  const asked=url.searchParams.get("images");
  if(asked!==null){
   const ids=asked.split(",");
   if(ids.length>50||ids.some(x=>!/^[0-9a-f]{64}$/.test(x)))return send({error:"Invalid image list."},400);
   const have=(await db.prepare(`SELECT id FROM studio_images WHERE owner=? AND id IN (${ids.map(()=>"?").join(",")})`).bind(uid,...ids).all<{id:string}>()).results.map(r=>r.id);
   return send({missing:ids.filter(x=>!have.includes(x))});
  }
  const image=url.searchParams.get("image");
  if(image!==null){
   const row=await db.prepare("SELECT data FROM studio_images WHERE owner=? AND id=?").bind(uid,image).first<{data:string}>();
   return row?send({data:row.data}):send({error:"No saved image found."},404);
  }
  const offset=Math.max(0,parseInt(url.searchParams.get("offset")||"0")||0);
  return send((await db.prepare("SELECT id,title,created FROM studio_snapshots WHERE owner=? ORDER BY created DESC,id DESC LIMIT 21 OFFSET ?").bind(uid,offset).all()).results);
 }
 if(request.method!=="POST"||request.headers.get("origin")!==url.origin||!request.headers.get("content-type")?.startsWith("application/json"))return send({error:"Invalid request."},403);
 const raw=await request.text();
 if(new TextEncoder().encode(raw).length>1400000)return send({error:"This study is too large. Export a local copy."},413);
 let body;
 try{body=JSON.parse(raw)}catch{return send({error:"Invalid JSON."},400)}
 if(body?.image){
  const {id,data}=body.image;
  if(typeof data!=="string"||!/^data:image\/(webp|png|jpeg);base64,/.test(data))return send({error:"Invalid image."},400);
  const sum=[...new Uint8Array(await crypto.subtle.digest("SHA-256",new TextEncoder().encode(data)))].map(b=>b.toString(16).padStart(2,"0")).join("");
  if(sum!==id)return send({error:"Image does not match its reference."},400);
  await db.prepare("INSERT OR IGNORE INTO studio_images(owner,id,created,data) VALUES(?,?,?,?)").bind(uid,id,Date.now(),data).run();
  return send({id},201);
 }
 if(!body?.data?.rooms?.['First sketch']||typeof body.title!=="string"||!body.title.trim()||body.title.length>80)return send({error:"Name this version first."},400);
 const id=crypto.randomUUID();
 await db.prepare("INSERT INTO studio_snapshots(id,owner,created,title,payload) VALUES(?,?,?,?,?)").bind(id,uid,Date.now(),body.title.trim(),JSON.stringify(body.data)).run();
 return send({id},201);
}
