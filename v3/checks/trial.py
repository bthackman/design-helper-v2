from pilot import *
import pathlib,time
from hashlib import sha256
import pymupdf as pdf
out=Path('evidence');out.mkdir(exist_ok=True)
file='../studio.html'
def fill(sel,t):p.fill(sel,t)
def btn(t):p.get_by_role('button',name=t,exact=True).first.click()
def go(s):p.click('[data-page='+s+']')
def click(x):p.click('#tr-'+x)
def shot(name):
 with p.expect_download() as dl:btn('Export review HTML')
 dl.value.save_as(out/(name+'.html'))
 q=browser.new_page(viewport={'width':390,'height':844})
 q.goto((out/(name+'.html')).resolve().as_uri())
 assert q.locator('article:visible').count()==1
 assert q.evaluate('document.body.scrollWidth')==390
 q.click('#next');assert q.locator('article:visible').count()==1
 q.pdf(path=out/(name+'.pdf'),prefer_css_page_size=True,print_background=True)
 f=pdf.open(out/(name+'.pdf'));assert len(f)==2,len(f)
 for j,page in enumerate(f):
  assert abs(page.rect.width*25.4/72-420)<1
  assert page.get_images() and 'Working study' in page.get_text()
  pix=page.get_pixmap(matrix=pdf.Matrix(.55,.55));pix.save(out/(name+str(j)+'.png'))
 q.close()
def project():return dict(p.evaluate("JSON.parse(window.exportStudy()).projects.items"))[k]
def annotate(msg):
 fill('#tr-note',msg);click('pin')
 p.wait_for_function("document.querySelector('#tr-status').textContent.includes('Pinned')")
def draw(a,b):
 c=p.locator('#tr-canvas');c.evaluate("c=>c.scrollIntoView({block:'center'})");r=c.bounding_box()
 p.mouse.move(r['x']+r['width']*a[0],r['y']+r['height']*a[1]);p.mouse.down();p.mouse.move(r['x']+r['width']*b[0],r['y']+r['height']*b[1],steps=20);p.mouse.up()
for k,width in [('weather',1280),('ridge',390)]:
 p=new(file,width);p.select_option('#projectPicker',k);go('flow')
 isW=k=='weather'
 for a,t in zip(['question','test','next'],['Can the child leave dinner quietly?','Keep both bedroom doors on the same hall.','Check privacy at the north windows.'] if isW else ['Where does the walk downstairs end?','Follow the same stair in plan and section.','Check the opening and daylight at the lower landing.']):fill('[data-note='+a+']',t)
 go('trace')
 if isW:
  annotate('The hall keeps the route to the bathroom outside the shared room. The bedrooms now face the road.')
  draw((.521,.289),(.521,.316));draw((.521,.316),(.643,.316));draw((.643,.316),(.643,.289))
  annotate('A short night route is mostly a matter of bathroom placement. The earlier L also worked after moving the bathroom, at the expense of the kitchen.')
 else:
  click('overlay');annotate('The stair coincides on both floors. The blue walkout shows a garden room at the foot of the flight.')
  click('section');annotate('A three-metre change in grade connects two outdoor entrances. The section exposes the height of the void that the plan leaves ambiguous.')
 click('wall')
 assert p.locator('.desk-cards section').count()==2
 if isW:
  btn('Export review HTML');assert 'changed' in p.inner_text('#desk-alert')
  p.locator('.desk-cards select').first.select_option('Alternative')
 assert p.evaluate('document.body.scrollWidth')<=width
 shot('Weather' if isW else 'Cedar')
 if isW:p.once('dialog',lambda d:d.accept())
 btn('Build storyboard')
 assert p.locator('[data-field="story.0.claim"]').input_value()
 with p.expect_download() as ds:btn('Export storyboard HTML')
 assert 'Printing' not in Path(ds.value.path()).read_text()
 btn('Time scene');btn('Stop timer')
 assert project()['f']['story'][0]['actual']>=1
 btn('Overview');p.locator('summary:text("Try a revision")').click();btn('Run rehearsal');print(k,p.inner_text('[data-drill]'))
 btn('Trial log');btn('Add trial');p.fill('[data-field="trials.0.learning"]','PRIVATE_MARKER')
 assert 'PRIVATE_MARKER' not in p.evaluate("window.exportStudy()")
 btn('Versions');btn('Freeze review record')
 assert project()['f']['versions'][0]['status']=='Working draft'
 with p.expect_download() as dl:btn('Export all projects')
 archive=out/(k+'-reopen.html');dl.value.save_as(archive)
 assert 'PRIVATE_MARKER' not in archive.read_text()
 q=browser.new_page();q.on('pageerror',lambda e:errors.append(str(e)));q.goto(archive.resolve().as_uri());q.click('[data-page=flow]',timeout=2000)
 assert q.locator('.desk-cards img').count()==2
 q.close()
 if not isW:
  go('trace');click('single');p.fill('#tr-note','Changed plan');go('flow')
  assert p.locator('.desk-cards strong').last.inner_text()!='Source changed','a note is not a drawing change'
  go('trace');click('single');draw((.2,.2),(.3,.3));go('flow')
  assert p.locator('.desk-cards strong').last.inner_text()=='Source changed'
 p.close()
 print('PASS recovery',k,errors,flush=True)
assert not errors
browser.close()
