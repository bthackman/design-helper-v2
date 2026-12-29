from pilot import *
from tempfile import TemporaryDirectory
import shutil,hashlib,pymupdf as f
def compare(x):return [hashlib.sha256(p.get_pixmap().samples).hexdigest() for p in f.open(x)]
for name in ('Weather','Cedar'):
 with TemporaryDirectory() as tmp:
  copy=Path(tmp)/(name+'.html')
  shutil.copyfile('evidence/'+name+'.html',copy)
  p=browser.new_page(viewport={'width':390,'height':844})
  p.goto(copy.as_uri())
  p.pdf(path=tmp+'/reprint.pdf',prefer_css_page_size=True,print_background=True)
  orig=compare('evidence/'+name+'.pdf')
  assert orig==compare(tmp+'/reprint.pdf')
  print(name,'all printed page pixels matched',*orig)
  p.close()
browser.close()
