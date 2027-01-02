import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 for scale in [1,1.25,1.5]:
  p=b.new_page(device_scale_factor=scale)
  p.set_content(open(sys.argv[1]).read())
  for i in range(4):
   p.select_option('#state',index=i)
   assert p.eval_on_selector('#entry','e=>e.scrollWidth<=e.clientWidth')
   p.focus('#entry')
   if i%2:p.keyboard.press('Enter')
   else:p.click('#entry')
   assert p.is_visible('dialog')
   p.keyboard.press('Escape')
   p.wait_for_selector('dialog',state='hidden')
  p.close()
 print('12 UI prototype cases OK')
