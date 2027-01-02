import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8149','-d','/tmp/maps-check'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
import sys
L=[a.split(':') for a in sys.argv[1:]]  # like maths:5 statics:5
try:
  with sync_playwright() as pw:
    b=pw.chromium.launch()
    for W,cs in((390,'light'),(1366,'light'),(320,'dark')):
      p=b.new_context(viewport={'width':W,'height':844},color_scheme=cs,device_scale_factor=1).new_page();p.on('pageerror',lambda e:print('ERR',W,e));p.goto('http://localhost:8149/');p.wait_for_timeout(700)
      for k,l in L:
        p.evaluate(f"location.hash='{k}-{l}'");p.wait_for_timeout(900)
        p.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");p.wait_for_timeout(300)
        r=p.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('.fls a').length,document.querySelectorAll('.katex-error,mjx-merror').length,document.querySelectorAll('svg').length,document.documentElement.scrollHeight,[...document.querySelectorAll('.w *')].filter(e=>e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflowX==='visible'&&e.clientWidth&&!e.closest('svg,.katex,mjx-container')).slice(0,4).map(e=>e.className+':'+e.textContent.slice(0,40))]")
        print(W,k,l,r)
        # text that leaves its drawing, or sits on other text
        q=p.evaluate("""()=>{const o=[];document.querySelectorAll('svg').forEach(s=>{const v=s.viewBox?.baseVal;if(!v||v.width<300)return;const t=[...s.querySelectorAll('text')].map(x=>[x.textContent,x.getBBox()]);const n=s.getAttribute('aria-label')||s.closest('figure')?.textContent.slice(0,30)||'?';for(const[a,b]of t)if(b.width&&(b.x<v.x-1||b.x+b.width>v.x+v.width+1||b.y<v.y-1||b.y+b.height>v.y+v.height+2))o.push(n+' OUT '+a);for(let i=0;i<t.length;i++)for(let j=i+1;j<t.length;j++){const[x,y]=[t[i][1],t[j][1]];if(x.width&&y.width&&x.x+x.width-2>y.x&&y.x+y.width-2>x.x&&x.y+x.height-5>y.y&&y.y+y.height-5>x.y)o.push(n+' HIT '+t[i][0]+' / '+t[j][0])}});return[...new Set(o)]}""")
        if W==1366 and q:print('\n'.join(q))
        if W!=320:p.screenshot(path=f'/tmp/check-{W}-{k}-{l}.png',full_page=True)
finally:sv.kill()
