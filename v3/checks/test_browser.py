"""Browser tests for the Studio. Run from any folder: python v3/checks/test_browser.py
Set STUDIO to test another build, and CHROMIUM_PATH to use an installed browser. Everything is synthetic and offline."""
import json,os,re,tempfile,unittest
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE=Path(__file__).resolve().parent
STUDIO=Path(os.environ.get('STUDIO',HERE.parent/'studio.html')).resolve()
URL='https://studio.test/'
WORK='dh-site-bay-v1'

def setUpModule():
 global pw,browser
 pw=sync_playwright().start();browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'))
def tearDownModule():
 browser.close();pw.stop()

class Host:
 """Stands in for the private host. images=False behaves like a host from before image storage."""
 def __init__(self,images=True):self.images={} if images else None;self.versions=[];self.largest=0
 def handle(self,route):
  q=route.request
  if '/api/studies' not in q.url:return route.fulfill(content_type='text/html',body=STUDIO.read_text(encoding='utf8'))
  if q.method=='POST':
   self.largest=max(self.largest,len(q.post_data.encode()));body=q.post_data_json
   if len(q.post_data.encode())>1400000:return route.fulfill(status=413,json={'error':'This study is too large.'})
   if 'image' in body:self.images[body['image']['id']]=body['image']['data'];return route.fulfill(status=201,json={'id':body['image']['id']})
   self.versions.insert(0,body);return route.fulfill(status=201,json={'id':str(len(self.versions))})
  if '?id=' in q.url:return route.fulfill(json=self.versions[-int(q.url.split('=')[1])]['data'])
  if self.images is not None and '?images=' in q.url:return route.fulfill(json={'missing':[i for i in q.url.split('=')[1].split(',') if i not in self.images]})
  if self.images is not None and '?image=' in q.url:return route.fulfill(json={'data':self.images[q.url.split('=')[1]]})
  n=len(self.versions);route.fulfill(content_type='application/json',body=json.dumps([{'id':str(n-i),'created':1,'title':v['title']} for i,v in enumerate(self.versions)]))

class Studio(unittest.TestCase):
 def setUp(self):
  self.errors=[];self.contexts=[];self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
 def tearDown(self):
  for c in self.contexts:c.close()
  self.assertEqual(self.errors,[])
 def context(self,host=None):
  c=browser.new_context(accept_downloads=True);c.route('https://studio.test/**',(host or Host()).handle);self.contexts.append(c);return c
 def tab(self,c,url=URL):
  p=c.new_page();p.set_default_timeout(5000);p.on('pageerror',lambda e:self.errors.append(str(e)));p.goto(url);return p
 def answer(self,p,text=None):p.once('dialog',lambda d:d.accept(text) if text is not None else d.accept())
 def project(self,p,name):self.answer(p,name);p.click('#newproj')
 def names(self,p):return p.locator('#projectPicker option').all_inner_texts()
 def button(self,p,name):p.get_by_role('button',name=name,exact=True).first.click()
 def open(self,p,name):p.select_option('#projectPicker',label=name)
 def question(self,p,text):p.click('[data-page=flow]');p.fill('[data-note=question]',text)
 def asked(self,p):p.click('[data-page=flow]');return p.input_value('[data-note=question]')
 def draw(self,p):
  c=p.locator('#tr-canvas');c.scroll_into_view_if_needed();r=c.bounding_box()
  p.mouse.move(r['x']+80,r['y']+80);p.mouse.down();p.mouse.move(r['x']+180,r['y']+140,steps=5);p.mouse.up()
 def pin(self,p,note):
  p.click('[data-page=trace]');p.fill('#tr-note',note);self.draw(p);p.click('#tr-pin')
  p.wait_for_function("document.querySelector('#tr-status').textContent.includes('Pinned')")
 def text(self,p):return p.evaluate("k=>localStorage.getItem(k)",WORK)
 def settled(self,p):p.wait_for_function("k=>!localStorage.getItem(k).includes('data:image')",arg=WORK)
 def current(self,p):return dict(p.evaluate("JSON.parse(window.exportStudy()).projects.items"))[p.input_value('#projectPicker')]
 def label(self,p):return p.inner_text('#projectname')
 def picture(self,p,w=900,h=600,seed=1):
  """A noisy PNG, so it compresses about as badly as a real render."""
  data=p.evaluate("""([w,h,s])=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');for(let i=0;i<w;i+=6)for(let j=0;j<h;j+=6){s=(s*16807)%2147483647;x.fillStyle='#'+(s&0xffffff).toString(16).padStart(6,'0');x.fillRect(i,j,6,6)}return c.toDataURL()}""",[w,h,seed])
  import base64;f=Path(self.tmp.name)/f'render{seed}.png';f.write_bytes(base64.b64decode(data.split(',')[1]));return f
 def download(self,p,name):
  with p.expect_download() as d:self.button(p,name)
  f=Path(self.tmp.name)/d.value.suggested_filename;d.value.save_as(f);return f

class LocalFile(Studio):
 """Defect 1. A project made in the local file vanished on refresh."""
 def test_project_survives_refresh(self):
  p=self.tab(self.context(),STUDIO.as_uri());self.project(p,'Pond hut');self.question(p,'Where do skates come off?');self.pin(p,'Bench by the door')
  p.reload()
  self.assertIn('Pond hut',self.names(p));self.assertEqual(p.input_value('#projectPicker').startswith('p-'),True)
  self.assertEqual(self.asked(p),'Where do skates come off?')
  self.assertTrue(p.locator('.desk-cards img').evaluate('i=>i.decode().then(()=>i.naturalWidth>1000)'))
  self.assertFalse(p.is_visible('#saveState'))
 def test_blocked_storage_warns_and_asks_before_leaving(self):
  c=self.context();c.add_init_script("Storage.prototype.setItem=()=>{throw Error('blocked')}")
  p=self.tab(c,STUDIO.as_uri());self.assertIn('Not saved',p.inner_text('#saveState'))
  self.project(p,'Pond hut');seen=[]
  p.once('dialog',lambda d:(seen.append(d.type),d.accept()));p.reload();self.assertEqual(seen,['beforeunload'])
 def test_exported_copy_keeps_its_own_work(self):
  c=self.context();p=self.tab(c,STUDIO.as_uri());self.project(p,'Pond hut');self.question(p,'First');self.pin(p,'Plan');self.settled(p)
  f=self.download(p,'Export all projects');self.question(p,'Second')
  q=self.tab(c,f.as_uri());self.assertEqual(self.asked(q),'First');self.assertTrue(q.locator('.desk-cards img').evaluate('i=>i.decode().then(()=>i.naturalWidth>1000)'))
  self.question(q,'Third');q.reload();self.assertEqual(self.asked(q),'Third')
  p.reload();self.assertEqual(self.asked(p),'Second')

class TwoTabs(Studio):
 """Defect 2. The last tab to save erased the other tab's work."""
 def pair(self):
  c=self.context();a=self.tab(c);self.project(a,'Pond hut');self.question(a,'Start');return a,self.tab(c)
 def test_different_projects_both_survive(self):
  a,b=self.pair();self.project(b,'Boat shed');self.question(b,'Shed question');self.question(a,'Hut question')
  a.reload();self.open(a,'Boat shed');self.assertEqual(self.asked(a),'Shed question');self.open(a,'Pond hut');self.assertEqual(self.asked(a),'Hut question')
 def test_same_project_keeps_both_versions(self):
  a,b=self.pair();self.open(b,'Pond hut');self.asked(b);self.question(a,'From tab A')
  b.wait_for_selector('#saveState:visible');b.fill('[data-note=question]','From tab B')
  self.assertIn('not saved yet',b.inner_text('#saveState'));self.assertIn('From tab A',self.text(b));self.assertNotIn('From tab B',self.text(b))
  self.button(b,'Keep mine as a separate project');self.assertFalse(b.is_visible('#saveState'));a.reload()
  self.open(a,'Pond hut');self.assertEqual(self.asked(a),'From tab A');self.open(a,'Pond hut · other version');self.assertEqual(self.asked(a),'From tab B')
 def test_missed_event_still_cannot_overwrite(self):
  c=self.context();a=self.tab(c);self.project(a,'Pond hut');self.question(a,'Start')
  b=c.new_page();b.add_init_script("addEventListener('storage',e=>e.stopImmediatePropagation(),true)");b.goto(URL);self.open(b,'Pond hut');self.asked(b)
  self.question(a,'From tab A');b.fill('[data-note=question]','From tab B')
  self.assertIn('From tab A',self.text(b));self.button(b,'Use the other tab’s version');self.assertEqual(self.asked(b),'From tab A')
 def test_deleted_in_other_tab(self):
  a,b=self.pair();self.open(b,'Pond hut');self.asked(b);self.open(a,'Pond hut');self.answer(a);a.click('#delproj')
  b.wait_for_selector('#saveState:visible');self.button(b,'Close it here');self.assertNotIn('Pond hut',self.names(b));self.assertNotIn('Pond hut',self.text(b))
 def test_room_sketches_merge(self):
  c=self.context();a=self.tab(c);b=self.tab(c)
  for p in (a,b):p.select_option('#projectPicker','beds')
  a.fill('#idea','Sketch note from A');b.wait_for_function("document.querySelector('#idea').value==='Sketch note from A'")
  b.click('[data-mode=open]');b.close();a.reload();a.select_option('#projectPicker','beds');self.assertEqual(a.input_value('#idea'),'Sketch note from A')

class Revision(Studio):
 """Defect 3. Eleven typed characters moved the revision from D0 to D11."""
 def test_only_checkpoints_move_the_revision(self):
  p=self.tab(self.context());self.project(p,'Pond hut');self.assertTrue(self.label(p).endswith('D0'))
  p.locator('#moduleRoot textarea, #moduleRoot input').first.press_sequentially('Skating hut')
  p.click('[data-page=trace]');p.locator('#tr-note').press_sequentially('Eleven char');self.assertTrue(self.label(p).endswith('D0'),self.label(p))
  self.draw(p);self.assertIn('D0 · design changed since',self.label(p))
  self.answer(p,'First plan');p.click('#checkpoint');self.assertTrue(self.label(p).endswith('D1'),self.label(p))
  p.reload();self.assertTrue(self.label(p).endswith('D1'));p.click('[data-page=flow]');self.assertIn('D1 · First plan',p.inner_text('#moduleRoot'))
 def test_register_record_stays_current_while_typing(self):
  p=self.tab(self.context());self.project(p,'Pond hut');p.click('[data-page=delivery]');self.button(p,'Register')
  p.locator('summary',has_text='A02').click();p.fill('[data-field="items.1.file"]','plan.pdf');p.fill('[data-field="items.1.owner"]','Test')
  f=Path(self.tmp.name)/'plan.pdf';f.write_bytes(b'synthetic');p.set_input_files('[data-scan]',str(f));p.wait_for_function("document.querySelector('[data-message]').textContent.includes('Scanned')")
  self.button(p,'Bind new records to this revision');self.question(p,'A new question about the bench');p.click('[data-page=project]')
  p.locator('#moduleRoot textarea').first.fill('Some more words');p.click('[data-page=delivery]');self.button(p,'Register')
  self.assertIn('Matched',p.locator('summary',has_text='A02').inner_text())
 def test_dismissed_checkpoint_changes_nothing(self):
  p=self.tab(self.context());self.project(p,'Pond hut');p.once('dialog',lambda d:d.dismiss());p.click('#checkpoint');self.assertTrue(self.label(p).endswith('D0'))

class Captures(Studio):
 """Defect 4. Correcting a note marked the pinned drawing as changed."""
 def test_note_is_not_a_drawing_change(self):
  p=self.tab(self.context());self.project(p,'Pond hut');self.pin(p,'Bnech by the door')
  status=lambda:(p.click('[data-page=flow]'),p.locator('.desk-cards strong').first.inner_text())[1]
  p.fill('#tr-note','Bench by the door');self.assertNotEqual(status(),'Source changed')
  p.click('[data-page=trace]');self.draw(p);self.assertEqual(status(),'Source changed')

class Projects(Studio):
 """Defect 5. Projects could not be deleted or duplicated."""
 def test_duplicate_then_delete(self):
  p=self.tab(self.context());self.project(p,'Pond hut');self.question(p,'Start');self.pin(p,'Plan');self.settled(p);p.click('[data-page=flow]')
  self.answer(p,'Pond hut B');p.click('#dupproj');self.question(p,'Changed');self.open(p,'Pond hut');self.assertEqual(self.asked(p),'Start')
  p.once('dialog',lambda d:d.dismiss());p.click('#delproj');self.assertIn('Pond hut',self.names(p))
  self.answer(p);p.click('#delproj');p.wait_for_timeout(200);p.reload();self.assertNotIn('Pond hut',self.names(p));self.assertIn('Pond hut B',self.names(p))
  self.open(p,'Pond hut B');self.assertEqual(self.asked(p),'Changed')
  self.assertTrue(p.locator('.desk-cards img').evaluate('i=>i.decode().then(()=>i.naturalWidth>1000)'),'the copy keeps the shared image')
 def test_deleting_removes_images(self):
  p=self.tab(self.context());self.project(p,'Pond hut');self.pin(p,'Plan');self.settled(p)
  count="new Promise(r=>{const o=indexedDB.open('dh-images');o.onsuccess=()=>{const q=o.result.transaction('images').objectStore('images').count();q.onsuccess=()=>r(q.result)}})"
  self.assertEqual(p.evaluate(count),1);self.answer(p);p.click('#delproj');p.wait_for_timeout(300);self.assertEqual(p.evaluate(count),0)
 def test_built_in_projects_cannot_be_deleted(self):
  p=self.tab(self.context());p.select_option('#projectPicker','weather');self.assertFalse(p.is_visible('#delproj'));self.assertTrue(p.is_visible('#dupproj'))
 def test_open_an_export(self):
  p=self.tab(self.context());self.project(p,'Pond hut');self.question(p,'Start');self.pin(p,'Plan');self.settled(p);f=self.download(p,'Export all projects')
  q=self.tab(self.context());self.project(q,'Mine');q.set_input_files('#exportFile',str(f));q.wait_for_selector('#saveState:visible')
  self.assertIn('Added Pond hut',q.inner_text('#saveState'));q.reload();self.assertIn('Mine',self.names(q));self.open(q,'Pond hut');self.assertEqual(self.asked(q),'Start')
  self.assertTrue(q.locator('.desk-cards img').evaluate('i=>i.decode().then(()=>i.naturalWidth>1000)'))
  q.set_input_files('#exportFile',str(f));q.wait_for_function("document.querySelector('#saveState').textContent.includes('already here')")

class Client(Studio):
 """Client information has its own tab: people, grouped questions, answers that survive reload and feed Brief evidence."""
 def test_questions_answers_and_evidence(self):
  p=self.tab(self.context(),STUDIO.as_uri());self.project(p,'Pond hut');p.click('[data-page=project]')
  self.button(p,'Client');self.button(p,'Add person');p.fill('[data-o=people][data-k=name]','Owner')
  p.fill('[data-askgroup]','Skating');p.fill('[data-askq]','When do you skate?');self.button(p,'Add question')
  p.fill('[data-askgroup]','Skating');p.fill('[data-askq]','Where do skates dry?');self.button(p,'Add question')
  self.assertIn('0 of 2 answered',p.inner_text('.dhd').lower())
  a=p.locator('[data-o=asks][data-k=answer]').first;a.fill('Every evening after dinner')
  p.locator('[data-o=asks][data-k=status]').first.select_option('Answered')
  p.locator('[data-o=asks][data-k=who]').first.select_option(label='Owner')
  p.reload();p.click('[data-page=project]');self.button(p,'Client')
  self.assertIn('1 of 2 answered',p.inner_text('.dhd').lower());self.assertIn('Skating · 1/2',p.inner_text('.dhd'))
  self.assertEqual(p.locator('[data-o=asks][data-k=answer]').first.input_value(),'Every evening after dinner')
  self.button(p,'Send to Brief evidence');self.assertIn('in brief evidence',p.inner_text('.dhd').lower())
  self.button(p,'Brief');self.assertIn('Client · Owner',p.inner_text('.dhd'));f=self.current(p)['d']['fragments'][-1];self.assertEqual((f['kind'],f['text']),('Occupant need','Every evening after dinner'));self.assertIn('When do you skate?',f['original'])
 def test_older_project_gains_client_tab(self):
  p=self.tab(self.context());p.select_option('#projectPicker','weather');p.click('[data-page=project]');self.button(p,'Client')
  self.assertIn('Who is the client?',p.inner_text('.dhd'))
 def test_project_page_link_only_when_set(self):
  p=self.tab(self.context(),STUDIO.as_uri());self.assertFalse(p.is_visible('#projpage'))
  f=Path(self.tmp.name)/'linked.html';f.write_text(STUDIO.read_text(encoding='utf-8').replace('<html lang="en"','<html lang="en" data-project-page="../Project.html"',1),encoding='utf-8')
  q=self.tab(self.context(),f.as_uri());self.assertTrue(q.is_visible('#projpage'));self.assertTrue(q.get_attribute('#projpage','href').endswith('Project.html'))

PICK="""(()=>{const h=()=>navigator.storage.getDirectory().then(d=>d.getFileHandle('project.studio.json',{create:true}));
 window.showSaveFilePicker=h;window.showOpenFilePicker=()=>h().then(x=>[x])})()"""
READ="navigator.storage.getDirectory().then(d=>d.getFileHandle('project.studio.json')).then(h=>h.getFile()).then(f=>f.text())"
class ProjectFile(Studio):
 """The workspace lives in a file the designer picks; browser storage is only a cache. Pickers return a private test file."""
 def linked(self,c):
  c.add_init_script(PICK);p=self.tab(c);self.project(p,'Pond hut');self.question(p,'Where do skates come off?')
  p.click('#fileBtn');self.button(p,'Create a project file')
  p.wait_for_function("document.querySelector('#saveNote').textContent.startsWith('Saved to project.studio.json')");return p
 def saved(self,p):return json.loads(p.evaluate(READ))
 def test_changes_reach_the_file(self):
  c=self.context();p=self.linked(c);self.question(p,'Skates dry by the stove')
  p.wait_for_function(READ.replace('f.text())',"f.text()).then(t=>t.includes('Skates dry by the stove'))"))
  b=self.saved(p);self.assertEqual(b['format'],'design-helper-studio');self.assertIn('Pond hut',json.dumps(b['studio']))
  self.assertIn('Project file',p.inner_text('#fileBtn'))
 def test_file_wins_after_browser_storage_is_cleared(self):
  c=self.context();p=self.linked(c);self.question(p,'Kept in the file');p.wait_for_timeout(900)
  p.evaluate("localStorage.clear()");p.reload();p.wait_for_function("document.querySelector('#saveNote').textContent.startsWith('Saved to')")
  self.assertIn('Pond hut',self.names(p));self.open(p,'Pond hut');self.assertEqual(self.asked(p),'Kept in the file')
 def test_edit_made_elsewhere_arrives_on_focus(self):
  c=self.context();p=self.linked(c);p.wait_for_timeout(900)
  p.evaluate("""async()=>{const d=await navigator.storage.getDirectory(),h=await d.getFileHandle('project.studio.json'),t=await (await h.getFile()).text();
   const w=await h.createWritable();await w.write(t.replaceAll('Where do skates come off?','Edited on another computer'));await w.close()}""")
  with p.expect_navigation():p.evaluate("dispatchEvent(new Event('focus'))")
  p.wait_for_function("document.querySelector('#saveNote').textContent.startsWith('Saved to')")
  self.open(p,'Pond hut');self.assertEqual(self.asked(p),'Edited on another computer')
 def test_button_hidden_without_file_access(self):
  c=self.context();c.add_init_script("delete window.showSaveFilePicker;delete window.showOpenFilePicker");p=self.tab(c)
  self.assertFalse(p.is_visible('#fileBtn'))

class Versions(Studio):
 """Defect 6. Saved versions stopped at 1.4 MB, about 29 images."""
 def fill(self,p,n):
  self.project(p,'Pond hut');p.click('[data-page=delivery]');self.button(p,'Client pages')
  for i in range(n):
   self.button(p,'Add page');p.set_input_files(f'[data-client-image="{i}"]',str(self.picture(p,1400,900,i+1)));p.wait_for_selector(f'img[alt="Page {i+1} image"]')
 def save(self,p):
  self.button(p,'Saved versions');self.button(p,'Save private version');p.wait_for_function("document.querySelector('#syncMsg').textContent.includes('Private version saved')||document.querySelector('#syncMsg').textContent.includes('too large')",timeout=20000);return p.inner_text('#syncMsg')
 def restore(self,host):
  q=self.tab(self.context(host));self.button(q,'Saved versions');q.locator('#archiveList button').first.wait_for();self.answer(q)
  with q.expect_navigation(timeout=20000):q.locator('#archiveList button').first.click()
  self.open(q,'Pond hut');q.click('[data-page=delivery]');self.button(q,'Client pages');return q
 def test_many_images_save_and_reopen_on_another_device(self):
  host=Host();p=self.tab(self.context(host));self.fill(p,8);self.assertIn('Private version saved',self.save(p))
  self.assertGreater(sum(map(len,host.images.values())),1400000,'the images together pass the old limit')
  self.assertLess(len(json.dumps(host.versions[0])),150000);self.assertNotIn('data:image',json.dumps(host.versions[0]));self.assertLess(len(self.text(p)),150000)
  q=self.restore(host);self.assertEqual(q.locator('img[alt$="image"]').evaluate_all('a=>Promise.all(a.map(i=>i.decode().then(()=>i.naturalWidth)))'),[1400]*8)
 def test_older_host_still_works(self):
  host=Host(images=False);p=self.tab(self.context(host));self.fill(p,1);self.save(p);self.assertIn('data:image',json.dumps(host.versions[0]))
  q=self.restore(host);self.assertEqual(q.locator('img[alt="Page 1 image"]').evaluate('i=>i.decode().then(()=>i.naturalWidth)'),1400)
 def test_older_host_says_when_images_stay_behind(self):
  host=Host(images=False);p=self.tab(self.context(host));self.fill(p,8);self.assertIn('images stay in this browser',self.save(p));self.assertEqual(len(host.versions),1)

class Dimensions(Studio):
 FILE=HERE.parent/'dimensions.example.json'
 def test_read_compare_and_save(self):
  p=self.tab(self.context());self.project(p,'Pond hut');p.click('[data-page=scheme]');p.click('#dimensions summary');p.set_input_files('[data-dims-file]',str(self.FILE))
  p.wait_for_selector('[data-dims=apply]:visible');p.click('[data-dims=apply]');self.assertIn('all values agree',p.inner_text('#dimensions summary'))
  s=self.current(p)['s'];source=json.loads(self.FILE.read_text());self.assertEqual(s['site']['w'],source['site']['w']);self.assertEqual([o['id'] for o in s['options']],[o['id'] for o in source['schemes']])
  p.locator('details[data-section=geometry] summary').click();p.locator('details[data-section=geometry] input[type=number]').nth(2).fill('13');self.assertIn('1 value differs',p.inner_text('#dimensions summary'));self.assertIn('width · Studio 13 m · file 12 m',p.inner_text('#dimensions'))
  p.click('[data-page=delivery]');self.button(p,'Close-out');self.assertIn('differs from the dimensions file',p.locator('[data-report]').text_content())
  p.click('[data-page=scheme]');p.click('#dimensions summary');f=self.download(p,'Save dimensions file');saved=json.loads(f.read_text())
  self.assertEqual(saved['schemes'][0]['blocks'][0]['w'],13);self.assertEqual(saved['rooms'][0]['rects'],source['rooms'][0]['rects']);self.assertIn('all values agree',p.inner_text('#dimensions summary'))
 def test_bad_file_is_refused(self):
  p=self.tab(self.context());self.project(p,'Pond hut');p.click('[data-page=scheme]');p.click('#dimensions summary');before=self.current(p)['s']
  f=Path(self.tmp.name)/'bad.json';raw=json.loads(self.FILE.read_text());raw['schemes'][0]['blocks'][0]['w']='12';f.write_text(json.dumps(raw));p.set_input_files('[data-dims-file]',str(f))
  p.wait_for_function("document.querySelector('#dimensions [role=status]').textContent.includes('Not read')");self.assertIn('width needs a positive number',p.inner_text('#dimensions'));self.assertEqual(self.current(p)['s'],before)

class ClientExport(Studio):
 def test_client_pages(self):
  p=self.tab(self.context());self.project(p,'Pond hut');self.question(p,'INTERNAL QUESTION');self.pin(p,'INTERNAL FINDING');p.click('[data-page=delivery]');self.button(p,'Client pages')
  self.button(p,'Add a page for each current capture');self.button(p,'Add page');self.button(p,'Export client HTML');self.assertIn('needs a headline',p.inner_text('[data-message]'));self.assertIn('Page 2 needs an image',p.inner_text('[data-message]'))
  p.set_input_files('[data-client-image="1"]',str(self.picture(p)));p.wait_for_selector('img[alt="Page 2 image"]')
  p.fill('[data-field="client.pages.0.headline"]','Skates come off beside the fire');p.fill('[data-field="client.pages.1.headline"]','Skates come off beside the fire')
  self.button(p,'Export client HTML');self.assertIn('repeats a headline',p.inner_text('[data-message]'))
  p.fill('[data-field="client.pages.1.headline"]','The pond stays in view <all winter>');f=self.download(p,'Export client HTML');html=f.read_text()
  for word in ('INTERNAL','D0','Working study','Do not scale','Source changed'):self.assertNotIn(word,re.sub(r'data:image[^"]+','',html))
  q=self.tab(self.context(),f.as_uri());self.assertEqual(q.locator('section').count(),2)
  for i in range(2):self.assertEqual((q.locator('section').nth(i).locator('h1').count(),q.locator('section').nth(i).locator('img').count()),(1,1))
  self.assertEqual(q.locator('h1').nth(1).inner_text(),'The pond stays in view <all winter>');self.assertTrue(q.locator('img').last.evaluate('i=>i.decode().then(()=>i.naturalWidth===900)'))
  self.assertEqual(q.pdf(prefer_css_page_size=True).count(b'/Type /Page\n'),2)

if __name__=='__main__':unittest.main()
