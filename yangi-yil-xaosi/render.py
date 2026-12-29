import sys,pathlib
from playwright.sync_api import sync_playwright
k,n=int(sys.argv[1]),int(sys.argv[2]); test=len(sys.argv)>3
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto(pathlib.Path('scene.html').resolve().as_uri()); pg.wait_for_function('window.READY===true')
    N=round(pg.evaluate('DURATION')*30)
    ids=[int(t*30) for t in (2,9,19,26,33,42,50,58)] if test else range(k,N,n)
    for i in ids:
        pg.evaluate(f'renderFrame({i}/30)'); pg.screenshot(path=f'frames/f_{i:05d}.jpg',type='jpeg',quality=92)
    print(N/30); b.close()
