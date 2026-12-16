"""웹·포트폴리오 참고 사이트를 직접 내려 보며 코드·로그·움직임을 잰다.

사용: python site_probe.py <주소> <이름> <출력 폴더> [브라우저 채널, 기본 msedge]
필요: playwright (python -m playwright install 또는 설치된 Edge·Chrome 채널)
출력: <출력 폴더>/<이름>/p00~p13.png(1440×900, 600px씩 내림), reduced.png·reduced2.png(움직임 줄이기),
      m0.png(390 폭), probe.json(만든 도구·라이브러리·스크롤 방식·관성·sticky/fixed 수·전환 곡선·
      움직임 줄이기 규칙·캔버스 종류·자료 무게·콘솔 오류). 저장한 그림은 한 장씩 직접 연다.
로그인·쿠키 동의·양식 제출은 하지 않는다. 결과 그림과 수치는 이 저장소에 올리지 않는다.
"""
import sys, json, pathlib, collections
from playwright.sync_api import sync_playwright
url, name = sys.argv[1], sys.argv[2]
out = pathlib.Path(sys.argv[3]) / name; out.mkdir(parents=True, exist_ok=True)
A=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
HOOK = r"""
(()=>{const R=window.__probe={raf:0,wheel:0,wheelPrevent:0,scrollL:0,touch:0,io:0,ctx:{},ro:0};
const raf=window.requestAnimationFrame; window.requestAnimationFrame=function(f){R.raf++;return raf.call(this,f)};
const ael=EventTarget.prototype.addEventListener; EventTarget.prototype.addEventListener=function(t,f,o){
 if(t==='wheel'||t==='mousewheel')R.wheel++; if(t==='scroll')R.scrollL++; if(t==='touchmove')R.touch++; return ael.call(this,t,f,o)};
const pd=Event.prototype.preventDefault; Event.prototype.preventDefault=function(){if(this.type==='wheel')R.wheelPrevent++;return pd.call(this)};
const gc=HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext=function(t,...a){R.ctx[t]=(R.ctx[t]||0)+1;return gc.call(this,t,...a)};
const IO=window.IntersectionObserver; if(IO) window.IntersectionObserver=function(...a){R.io++;return new IO(...a)};
})();"""
info={'url':url}; cons=[]; errs=[]; net=collections.Counter(); bytes_=collections.Counter(); hosts=collections.Counter(); scripts=[]
with sync_playwright() as p:
  b=p.chromium.launch(channel=(sys.argv[4] if len(sys.argv)>4 else 'msedge'),headless=True,args=A)
  pg=b.new_page(viewport={'width':1440,'height':900})
  pg.add_init_script(HOOK)
  pg.on('console',lambda m: cons.append(f'{m.type}: {m.text[:140]}') if m.type in ('error','warning') else None)
  pg.on('pageerror',lambda e: errs.append(str(e)[:160]))
  def onresp(r):
    t=r.request.resource_type; net[t]+=1
    try: bytes_[t]+=int(r.headers.get('content-length') or 0)
    except: pass
    h=r.url.split('/')[2] if '://' in r.url else ''; hosts[h]+=1
    if t=='script': scripts.append(r.url.split('?')[0][-90:])
  pg.on('response',onresp)
  try: pg.goto(url, timeout=45000, wait_until='domcontentloaded')
  except Exception as e: print(json.dumps({'url':url,'error':str(e)[:200]})); sys.exit()
  pg.wait_for_timeout(6000)
  info['stack']=pg.evaluate(r"""()=>{const g=window, s=[...document.scripts].map(x=>(x.src||'')+' '+(x.textContent||'').slice(0,4000)).join(' ');
   const has=(re)=>re.test(s);
   const gen=document.querySelector('meta[name=generator]');
   return {generator:gen?gen.content:null,
    gsap:!!g.gsap||has(/gsap/i), scrollTrigger:!!g.ScrollTrigger||has(/ScrollTrigger/), lenis:!!g.lenis||!!g.Lenis||has(/lenis/i)||document.documentElement.className.includes('lenis'),
    locomotive:has(/locomotive/i)||!!document.querySelector('[data-scroll-container]'), three:!!g.__THREE__||has(/three(\.module)?(\.min)?\.js|THREE\./), threeVer:g.__THREE__||null, ogl:has(/\bogl\b/i), pixi:!!g.PIXI, swiper:!!g.Swiper,
    barba:!!g.barba||has(/barba/i), framer:!!document.querySelector('[data-framer-name],[data-framer-component-type]')||has(/framer/i), webflow:!!g.Webflow||has(/webflow/i),
    next:!!g.__NEXT_DATA__||!!document.getElementById('__next'), nuxt:!!g.__NUXT__, astro:!!document.querySelector('astro-island'), react:!!document.querySelector('[data-reactroot]')||has(/react/i), vue:!!document.querySelector('[data-v-app]')||has(/vue/i), svelte:has(/svelte/i)}}""")
  H=900; steps=[]
  def snap():
    return pg.evaluate(r"""()=>{const els=[...document.querySelectorAll('img,video,canvas,h1,h2,h3,section,figure,a,[class*=card],[class*=project],[class*=work]')].slice(0,600);
      return els.map(e=>{const r=e.getBoundingClientRect();const cs=getComputedStyle(e);return [Math.round(r.top),Math.round(r.left),Math.round(r.width),Math.round(r.height),cs.transform,cs.opacity,cs.clipPath,cs.filter]})}""")
  prev=snap()
  for i in range(14):
    y0=pg.evaluate('scrollY')
    pg.mouse.move(720,450); pg.mouse.wheel(0,600); pg.wait_for_timeout(250)
    mid=snap()
    pg.wait_for_timeout(1050)
    cur=snap(); y1=pg.evaluate('scrollY')
    n=min(len(prev),len(cur))
    moved=sum(1 for a,c in zip(prev[:n],cur[:n]) if abs(a[0]-c[0])>3 or abs(a[1]-c[1])>3)
    tf=sum(1 for a,c in zip(prev[:n],cur[:n]) if a[4]!=c[4]); op=sum(1 for a,c in zip(prev[:n],cur[:n]) if a[5]!=c[5]); cl=sum(1 for a,c in zip(prev[:n],cur[:n]) if a[6]!=c[6] or a[7]!=c[7])
    settle=sum(1 for a,c in zip(mid[:n],cur[:n]) if abs(a[0]-c[0])>3)   # 휠을 멈춘 뒤에도 움직인 요소 = 부드러운 스크롤 관성
    steps.append({'dy':y1-y0,'moved':moved,'transform':tf,'opacity':op,'clip_filter':cl,'inertia':settle})
    pg.screenshot(path=str(out/f'p{i:02d}.png'))
    prev=cur
  info['steps']=steps
  info['dom']=pg.evaluate(r"""()=>{const all=[...document.querySelectorAll('body *')];const c={sticky:0,fixed:0,anim:0};const ease=new Map(),dur=new Map();
    for(const e of all.slice(0,4000)){const s=getComputedStyle(e);if(s.position==='sticky')c.sticky++;if(s.position==='fixed')c.fixed++;if(s.animationName!=='none')c.anim++;
     if(s.transitionDuration!=='0s'){ease.set(s.transitionTimingFunction,(ease.get(s.transitionTimingFunction)||0)+1);dur.set(s.transitionDuration,(dur.get(s.transitionDuration)||0)+1)}}
    let rm=0,sheets=0;for(const sh of document.styleSheets){try{for(const r of sh.cssRules){if(r.media&&/reduced-motion/.test(r.media.mediaText))rm++}sheets++}catch(e){}}
    const top=m=>[...m].sort((a,b)=>b[1]-a[1]).slice(0,3).map(x=>x[0]+' ×'+x[1]);
    return {...c,ease:top(ease),dur:top(dur),reducedMotionRules:rm,readableSheets:sheets,docHeight:document.documentElement.scrollHeight,
      imgs:document.images.length,videos:document.querySelectorAll('video').length,canvas:document.querySelectorAll('canvas').length,
      fonts:[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family.replace(/"/g,'')+' '+f.weight).slice(0,8),
      headings:[...document.querySelectorAll('h1,h2')].slice(0,6).map(h=>h.textContent.trim().slice(0,40)+' @'+getComputedStyle(h).fontSize)}}""")
  info['probe']=pg.evaluate('window.__probe')
  info['net']=dict(net); info['kb']={k:v//1024 for k,v in bytes_.items()}; info['hosts']=hosts.most_common(5); info['scripts']=scripts[:12]
  info['console']=cons[:8]; info['errors']=errs[:5]
  # 움직임 줄이기 설정에서 다시 열기
  ctx=b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce'); r=ctx.new_page()
  try:
    r.goto(url,timeout=45000,wait_until='domcontentloaded'); r.wait_for_timeout(5000); r.screenshot(path=str(out/'reduced.png'))
    r.mouse.wheel(0,1800); r.wait_for_timeout(1200); info['reduced_dy']=r.evaluate('scrollY'); r.screenshot(path=str(out/'reduced2.png'))
  except Exception as e: info['reduced_err']=str(e)[:100]
  # 휴대폰 폭
  m=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); mp=m.new_page()
  try:
    mp.goto(url,timeout=45000,wait_until='domcontentloaded'); mp.wait_for_timeout(5000); mp.screenshot(path=str(out/'m0.png'))
    info['mobile']={'sw':mp.evaluate('document.documentElement.scrollWidth'),'h':mp.evaluate('document.documentElement.scrollHeight')}
  except Exception as e: info['mobile_err']=str(e)[:100]
  b.close()
(out/'probe.json').write_text(json.dumps(info,ensure_ascii=False,indent=1),encoding='utf-8')
print(name,'ok')
