from playwright.sync_api import sync_playwright
from pathlib import Path
import time
html=(Path(__file__).resolve().parents[1]/'index.html').read_text()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':1440,'height':960},device_scale_factor=1)
 errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 page.set_content(html);page.wait_for_timeout(700)
 print('initial',page.evaluate('({ready:!!vp,gl:!!gl,ctx:!!ctx,catalogue:Object.keys(catalogue).length,mode,selected})'),errs,flush=True)
 assert not page.locator('#err').is_visible();assert not errs
 page.locator('#auto').uncheck();page.locator('#sound').click()
 for mode in ['studio','press','cut','ragdoll','vehicle','relax','rage']:
  page.locator(f'[data-mode={mode}]').click();page.wait_for_timeout(180)
  assert page.evaluate('pieces.length>0'); assert page.evaluate('mode')==mode
  if mode=='rage':
   print('rage aim',page.evaluate('roomHit(canvas.clientWidth/2,canvas.clientHeight/2)'),flush=True)
  page.locator('#interact').click(); print(mode,page.evaluate('({health,selected,pieces:pieces.length,particles:particles.length})'),flush=True)
  assert page.evaluate('health')<100,mode
  page.evaluate('for(let i=0;i<60&&!cleared;i++)interact()');assert page.evaluate('cleared'),mode
  if mode=='rage':
   page.locator('#nextTarget').click();page.wait_for_timeout(150);assert page.evaluate('station===1&&!cleared');old=page.evaluate('fp.z');page.keyboard.down('w');page.wait_for_timeout(400);page.keyboard.up('w');assert page.evaluate('fp.z')<old
 print('xp',page.evaluate('life'),flush=True)
 page.locator('[data-mode=studio]').click();page.evaluate('life.xp=999;renderLibrary()');assert page.evaluate('Object.keys(catalogue).every(k=>{chooseMaterial(k);return pieces.length>0})');print('All 134 catalogue models generated')
 page.locator('[data-mode=press]').click();page.wait_for_timeout(200);page.locator('#record').click();page.wait_for_timeout(600);page.locator('#interact').click();page.wait_for_timeout(500);page.locator('#record').click();page.wait_for_timeout(500);assert page.evaluate('clipBlob?.size>0');print('Recording generated')
 page.locator('#sound').click();page.locator('#ambient').check();assert page.evaluate('!!room');page.locator('#ambient').uncheck();assert page.evaluate('!room');assert not errs,errs
 m=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1,has_touch=True,is_mobile=True);m.set_content(html);m.wait_for_timeout(350);assert m.evaluate('document.documentElement.scrollWidth<=innerWidth');b.close()
