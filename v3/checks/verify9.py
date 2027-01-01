from pilot import *
from tempfile import TemporaryDirectory
from pathlib import Path
import json
doc=Path('../studio.html').read_text()
for width in (390,1280):
 p=browser.new_page(viewport={'width':width,'height':840},has_touch=True,is_mobile=width<500)
 p.set_default_timeout(3000);p.on('pageerror',lambda e:errors.append(str(e)))
 payloads=[]
 def serve(r):
  if '/api/studies' not in r.request.url:return r.fulfill(content_type='text/html',body=doc)
  if r.request.method=='POST':
   payloads.append(r.request.post_data_json);return r.fulfill(json={'id':'1'})
  if '?id=' in r.request.url:return r.fulfill(json=payloads[0]['data'])
  return r.fulfill(json=[{'id':'1','created':1234,'title':'Test'}] if payloads else [])
 p.route('https://test.local/**',serve);p.goto('https://test.local/')
 def btn(t):p.get_by_role('button',name=t,exact=True).first.click()
 def pick(k):p.select_option('#projectPicker',k)
 def click(id):p.click('#tr-'+id)
 def field(k):return p.locator('[data-field="'+k+'"]')
 def txt():return p.inner_text('#moduleRoot')
 def export(b):
  with p.expect_download() as dl:btn(b)
  return Path(dl.value.path())
 sentinel='SYNTHETIC-PRIVATE-RETURN-2929'
 pick('bay');p.fill('#returned',json.dumps({'uid':sentinel,'source':'Revit'}));assert sentinel in p.inner_text('#result')
 pick('ridge');click('overlay');p.fill('#tr-note','original sentiment');p.locator('#tr-under').fill('60');click('pin')
 click('section');p.fill('#tr-note','Section at stair');click('pin');click('wall')
 p.locator('.desk-cards textarea').first.fill('')
 btn('Present studies')
 fr=p.frame_locator('dialog iframe')
 assert fr.locator('article').first.is_visible()
 assert 'original sentiment' not in fr.locator('body').text_content()
 btn('Close review')
 assert 'original sentiment' not in export('Export review HTML').read_text()
 p.locator('.desk-cards textarea').first.fill('New claim')
 p.locator('.desk-cards section').first.get_by_text('Open source').click()
 assert p.is_visible('#tr-ref') and p.input_value('#tr-under')=='60'
 click('wall');btn('Build storyboard')
 field('story.0.actual').fill('36');field('story.0.claim').fill('Changed')
 assert field('story.0.actual').input_value()==''
 btn('Add scene');field('story.2.pin').select_option(index=2);assert field('story.2.ref').input_value()=='A03'
 field('story.2.claim').fill('')
 btn('Export storyboard HTML')
 assert 'claim' in p.inner_text('[data-message]')
 field('story.2.claim').fill('Compare landing')
 p.click('[data-page=flow]');p.locator('.desk-cards textarea').first.fill('Updated from wall')
 p.click('[data-page=delivery]');btn('Storyboard')
 assert 'Finding changed' in txt()
 btn('Use new finding');assert field('story.0.claim').input_value()=='Updated from wall'
 h=export('Export storyboard HTML').read_text()
 assert 'original sentiment' not in h and 'Updated from wall' in h and 'Compare landing' in h
 btn('Saved versions');btn('Save private version')
 p.locator('#archiveList button').first.wait_for()
 assert sentinel not in json.dumps(payloads)
 assert sentinel not in p.evaluate('localStorage.getItem("dh-site-bay-v1")')
 file=export('Export all projects')
 assert sentinel not in file.read_text()
 with TemporaryDirectory() as tmp:
  out=Path(tmp)/'studio.html';out.write_bytes(file.read_bytes())
  q=browser.new_page();q.goto(out.as_uri());q.select_option('#projectPicker','bay',timeout=2500)
  assert q.input_value('#returned')=='';q.select_option('#projectPicker','ridge');q.click('[data-page=flow]');assert q.locator('.desk-cards img').count()==2;q.close()
 payloads[0]['data']['fields']['returned']=sentinel
 p.once('dialog',lambda d:d.accept())
 with p.expect_navigation():p.locator('#archiveList button').first.click()
 pick('bay');assert p.input_value('#returned')=='' and sentinel not in p.evaluate('localStorage.getItem("dh-site-bay-v1")')
 assert sentinel not in json.dumps(payloads[-1])
 print('PASS',width,'capture, clearing, storyboard, timing, offline, local and mock versions',flush=True)
 p.close()
assert not errors,errors
browser.close()
