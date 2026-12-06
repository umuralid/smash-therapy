from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from pathlib import Path
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(Path(__file__).resolve().parents[1])));Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/index.html'
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-gpu']); c=b.new_context();pg=c.new_page();pg.goto(url);pg.wait_for_function('navigator.serviceWorker.controller !== null',timeout=10000);print('SW active',pg.evaluate('navigator.serviceWorker.controller.scriptURL'));pg.locator('#auto').uncheck();pg.locator('#sound').click();pg.evaluate('for(let i=0;i<20&&!cleared;i++)interact()');assert pg.evaluate('life.xp')==10;pg.reload();assert pg.evaluate('life.xp')==10;c.set_offline(True);pg.reload();pg.wait_for_function('!!vp');assert pg.locator('#interact').is_enabled();print('offline reload and persistent XP: passed');b.close()
finally: server.shutdown()
