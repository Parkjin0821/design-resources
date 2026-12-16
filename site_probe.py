"""웹·포트폴리오 참고 사이트를 직접 내려 보며 코드·로그·움직임을 잰다.

사용: python site_probe.py <주소> <이름> <출력 폴더> [브라우저 채널, 기본 msedge]
필요: playwright (python -m playwright install 또는 설치된 Edge·Chrome 채널)
출력: <출력 폴더>/<이름>/p00~pNN.png(1440×900, 600px씩 페이지 끝까지, 최대 40장), reduced.png·reduced2.png(움직임 줄이기),
      m0.png(390 폭), probe.json(만든 도구·라이브러리·스크롤 방식·관성·sticky/fixed 수·전환 곡선·
      움직임 줄이기 규칙·캔버스 종류·자료 무게·콘솔 오류·휠로 내리는 동안의 프레임 시간). 저장한 그림은 한 장씩 직접 연다.
프레임 시간은 그래픽 카드 없이(소프트웨어) 그린 값이라 실제 기기보다 느리다. 같은 방법으로 잰 참고 사이트·이전 판과 비교하고,
다른 장면보다 튀는 구간(긴 프레임)을 찾는 데 쓴다. 정해진 지점 캡처만으로는 끊김을 볼 수 없다.
script_ms는 페이지 스크립트·배치 계산이 한 프레임을 50ms 넘게 붙잡은 기록(long-animation-frame)이라 기기와 덜 상관없다.
frame_ms만 길고 script_ms가 비어 있으면 소프트웨어 그리기 탓일 수 있으니 실제 기기에서 다시 본다.
콘솔에 'GPU stall due to ReadPixels'가 보이면 WebGL 화면을 CPU로 되읽는 중이라, 3D가 보이는 구간의 긴 프레임은 이 환경 탓이다.
그 구간은 3D만 따로 연 페이지의 값과 비교하고(칸 안이 더 느리면 고칠 일), 실제 기기 확인으로 남긴다.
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
  prev=snap(); still=0
  pg.evaluate("window.__ft=[];(function l(t){if(window.__lt)__ft.push(t-__lt);window.__lt=t;requestAnimationFrame(l)})(performance.now())")
  pg.evaluate("window.__lf=[];try{new PerformanceObserver(l=>l.getEntries().forEach(e=>__lf.push([Math.round(e.duration),(e.scripts||[]).slice(0,2).map(x=>(x.sourceURL||'').split('/').pop()+':'+x.sourceFunctionName+':'+Math.round(x.duration))]))).observe({type:'long-animation-frame'})}catch(e){window.__lf=null}")
  for i in range(40):   # 페이지 끝까지 (예전 14장 고정은 긴 페이지의 뒷부분을 못 봄)
    y0=pg.evaluate('scrollY'); pg.evaluate('__ft.length=0;if(__lf)__lf.length=0')
    pg.mouse.move(720,450)
    for _ in range(5): pg.mouse.wheel(0,120); pg.wait_for_timeout(40)   # 실제 휠처럼 나눠 굴림
    pg.wait_for_timeout(50)
    mid=snap()
    pg.wait_for_timeout(1050)
    cur=snap(); y1=pg.evaluate('scrollY')
    n=min(len(prev),len(cur))
    moved=sum(1 for a,c in zip(prev[:n],cur[:n]) if abs(a[0]-c[0])>3 or abs(a[1]-c[1])>3)
    tf=sum(1 for a,c in zip(prev[:n],cur[:n]) if a[4]!=c[4]); op=sum(1 for a,c in zip(prev[:n],cur[:n]) if a[5]!=c[5]); cl=sum(1 for a,c in zip(prev[:n],cur[:n]) if a[6]!=c[6] or a[7]!=c[7])
    settle=sum(1 for a,c in zip(mid[:n],cur[:n]) if abs(a[0]-c[0])>3)   # 휠을 멈춘 뒤에도 움직인 요소 = 부드러운 스크롤 관성
    ft=sorted(pg.evaluate('__ft.slice()')) or [0]; lf=pg.evaluate('__lf&&__lf.slice()')
    steps.append({'dy':y1-y0,'moved':moved,'transform':tf,'opacity':op,'clip_filter':cl,'inertia':settle,
                  'frame_ms':{'median':round(ft[len(ft)//2],1),'p95':round(ft[int(len(ft)*.95)],1),'max':round(ft[-1],1),'over100':sum(1 for x in ft if x>100)},
                  'script_ms':None if lf is None else {'n':len(lf),'max':max([x[0] for x in lf] or [0]),'who':[x[1] for x in sorted(lf,reverse=True)[:2]]}})
    pg.screenshot(path=str(out/f'p{i:02d}.png'))
    prev=cur
    still=still+1 if y1==y0 else 0
    if still>=2: break   # 두 번 연속 안 내려가면 끝(휠 가로채기 사이트는 dy 0이 이어질 수 있어 그림으로 확인)
  info['steps']=steps
  allf=[st['frame_ms'] for st in steps]
  info['frames']={'steps':len(steps),'worst_max_ms':max(f['max'] for f in allf),'steps_with_100ms_frames':[k for k,f in enumerate(allf) if f['over100']],
                  'worst_script_ms':max([(st['script_ms'] or {}).get('max',0) for st in steps] or [0])}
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
