from pilot import *
f='../studio.html'
p=new(f,390)
def btn(t):p.get_by_role('button',name=t,exact=True).first.click()
def go(s):p.click('[data-page='+s+']')
def val():return dict(p.evaluate("JSON.parse(window.exportStudy()).projects.items"))[p.input_value('#projectPicker')]
p.once('dialog',lambda d:d.accept('Branch library'))
btn('+ New project')
assert val()['s']['rooms']==[] and val()['d']['readings']==[]
go('flow');p.fill('[data-note=question]','Will the children’s room disrupt quiet reading?')
go('trace')
assert 'Weather Court' not in p.inner_text('#moduleRoot')
p.fill('#tr-note','Move the reading nook one bay.')
p.set_input_files('#tr-file','evidence/Weather0.png')
p.wait_for_function('document.querySelector("#tr-status").textContent.includes("attached")')
p.click('#tr-snapshot')
p.once('dialog',lambda d:d.accept())
p.set_input_files('#tr-file','evidence/Cedar0.png')
def img():return val()['drawings']['buildings'][0]['views'][0]
p.wait_for_function('document.querySelectorAll("#tr-history button").length===2')
assert img()['image']!=img()['history'][0]['ref']['image']
p.once('dialog',lambda d:d.accept());p.locator('#tr-history button').last.click()
assert img()['image']==img()['history'][0]['ref']['image']
print('PASS blank library, revision and reference restore')
p.locator('summary:text("Model task")').click()
for k in ['scope','model','locked','undo','frame','phase','level']:p.fill('[data-k='+k+']','Read only '+k)
o={'controls':[[0,0,0],[10,0,0],[0,30,0]],'objects':[dict(id='W01',uid='test-01',typeId='window',levelId='id1',width=800,height=1800,x=20,y=30,z=40,finish='wood',sill=800)]}
p.fill('[data-k=geometry]',json.dumps(o));btn('Freeze request')
ret=val()['task']['intent'];btn('Test repeat and rollback');assert '0 on repeat' in p.inner_text('[data-msg]')
ret['objects'][0]['sill']=950;p.fill('[data-return]',json.dumps(ret));btn('Compare against frozen request')
assert '+150 mm' in p.inner_text('[data-msg]')
p.fill('[data-k=decision]','Return to architect for review.');btn('Record decision')
p.fill('#tr-note','Review sightlines');btn('Compare against frozen request');assert '+150 mm' in p.inner_text('[data-msg]'),'a note must not make the task stale'
c=p.locator('#tr-canvas');c.scroll_into_view_if_needed();r=c.bounding_box();p.mouse.move(r['x']+60,r['y']+60);p.mouse.down();p.mouse.move(r['x']+120,r['y']+90,steps=4);p.mouse.up()
btn('Compare against frozen request');assert 'Stale' in p.inner_text('[data-msg]')
go('flow');assert 'Return to architect' in p.inner_text('#moduleRoot')
print('PASS task, stable repeat, discrepancy, decision, stale rejection')
go('delivery');btn('Trial log');btn('Add trial')
p.fill('[data-field="trials.0.learning"]','Private reflection');btn('Save on this device')
p.reload();go('delivery');btn('Trial log');btn('Load private log')
assert p.input_value('[data-field="trials.0.learning"]')=='Private reflection'
assert 'Private reflection' not in p.evaluate('window.exportStudy()')
btn('Register')
p.set_input_files('[data-scan]',['evidence/Weather.pdf','evidence/Cedar.pdf'])
p.wait_for_function('document.querySelector("[data-message]").textContent.includes("Scanned")')
assert len(val()['f']['inventory'])==2
btn('Versions');btn('Freeze review record')
old=val()['f']['versions'][0]
go('trace');p.fill('#tr-note','Changed after freeze')
assert old==val()['f']['versions'][0]
print('PASS local private recovery, no project leakage, two-file scan, frozen draft retention')
assert not errors,errors
browser.close()
