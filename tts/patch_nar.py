import sys, json, html
p, cues_path = sys.argv[1], sys.argv[2]
s = open(p, encoding='utf-8').read()
cues = json.load(open(cues_path, encoding='utf-8'))

def rep(a, b):
    global s
    assert s.count(a) == 1, ('not unique/missing', a[:90], s.count(a))
    s = s.replace(a, b)

# ---------- CSS ----------
rep(".body{padding:clamp(36px,5vw,72px) max(5vw,16px) 130px}",
    ".body{padding:clamp(36px,5vw,72px) max(5vw,16px) 240px}")
rep("#mot{margin-top:28px;", """.cta{display:inline-flex;align-items:center;gap:14px;margin-top:26px;padding:9px 24px 9px 9px;border-radius:999px;border:1px solid rgba(246,220,140,.6);background:linear-gradient(135deg,#f8e3a0,#d9a93b 55%,#b07a1c);color:#2a1606;font:700 17px/1.25 var(--u);cursor:pointer;text-align:left;box-shadow:0 14px 34px -14px rgba(217,169,59,.7);transition:transform .3s cubic-bezier(.2,.7,.2,1),box-shadow .3s}
.cta:hover{transform:translateY(-3px);box-shadow:0 20px 40px -14px rgba(217,169,59,.85)}
.cta small{display:block;font:500 13px var(--u);opacity:.78}
.cta .pl{width:48px;height:48px;flex:none;border-radius:50%;background:#2a0a0c;color:var(--goldl);display:grid;place-items:center;position:relative}
.cta .pl::before{content:"";position:absolute;inset:-5px;border-radius:50%;border:2px solid rgba(42,10,12,.55);animation:ping 2s infinite}
.cta svg{width:18px;height:18px}
@keyframes ping{from{transform:scale(.85);opacity:1}to{transform:scale(1.4);opacity:0}}
#dock>button{position:relative}
#nar{background:linear-gradient(135deg,#f6dc8c,#d9a93b)!important;color:#2a0a0c!important;margin:0 4px}
#nar .ring{position:absolute;inset:-4px;width:52px;height:52px;transform:rotate(-90deg);pointer-events:none}
#nar .ring circle{fill:none;stroke:var(--verm);stroke-width:3;stroke-linecap:round;stroke-dasharray:150.8;stroke-dashoffset:150.8}
#nar .ic{width:18px;height:18px}
#nar.on{animation:glow 1.6s ease-in-out infinite}
@keyframes glow{50%{box-shadow:0 0 0 7px rgba(217,169,59,.22)}}
#cap{position:fixed;left:50%;bottom:calc(max(14px,env(safe-area-inset-bottom,0px)) + 68px);transform:translate(-50%,14px);width:min(760px,calc(100% - 24px));padding:14px 22px 18px;border-radius:20px;opacity:0;visibility:hidden;transition:opacity .45s,transform .45s,visibility 0s .45s;z-index:39}
#cap.show{opacity:1;visibility:visible;transform:translate(-50%,0);transition:opacity .45s,transform .45s}
#cap .who{font:600 13px var(--u);color:var(--gold);display:flex;align-items:center;gap:8px;margin:0}
#cap .who i{width:8px;height:8px;border-radius:50%;background:var(--verm);animation:blink 1.2s infinite}
@keyframes blink{50%{opacity:.2}}
#capt{margin:6px 0 0;font:500 clamp(16px,1.9vw,19px)/1.5 var(--s);color:var(--ivory);max-width:none;min-height:3em}
#capt span{display:inline-block;animation:wIn .55s both cubic-bezier(.2,.7,.2,1);animation-delay:calc(var(--i)*32ms)}
@keyframes wIn{from{opacity:0;transform:translateY(9px)}}
#capbar{position:absolute;left:22px;right:22px;bottom:9px;height:2px;background:rgba(246,220,140,.16);border-radius:2px;overflow:hidden}
#capbar b{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--verm),var(--gold),var(--goldl))}
#mot{margin-top:28px;""")

# ---------- HTML ----------
rep("""        <div class="boards">""", """        <button type="button" class="cta" id="tour"><span class="pl"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l12.5-7.5z"/></svg></span><span>Nghe giới thiệu<small>Lời dẫn khoảng 5 phút · tự lật từng chương</small></span></button>
        <div class="boards">""")
rep("""  <div id="dots"></div>""", """  <div id="dots"></div>
  <button type="button" id="nar" aria-label="Nghe lời dẫn chương này" aria-pressed="false"><svg class="ring" viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="24"/></svg><svg class="ic" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l12.5-7.5z"/></svg></button>""")
cj = json.dumps(cues, ensure_ascii=False).replace('</', '<\\/')
rep("""<div id="cr"></div><div id="cd"></div>""", """<div id="cap" class="glass" aria-live="polite"><p class="who"><i></i>Lời dẫn · <b id="capc"></b></p><p id="capt"></p><div id="capbar"><b></b></div></div>
<script type="application/json" id="cues">""" + cj + """</script>

<div id="cr"></div><div id="cd"></div>""")

# ---------- JS ----------
# music ducking hook
rep("""    tick(){if(!ok())return;bell(A.ctx.currentTime,PEN[7]+12,.06)}""",
"""    tick(){if(!ok())return;bell(A.ctx.currentTime,PEN[7]+12,.06)},
    duck(d){if(!ok())return;A.music.gain.cancelScheduledValues(A.ctx.currentTime);A.music.gain.setTargetAtTime(d?.13:.6,A.ctx.currentTime,.5)}""")
# chapter change: switch narration
rep("""snd.chapter(i,i>was?1:-1)}""", """snd.chapter(i,i>was?1:-1);nar.follow(i)}""")

rep("""const fine=matchMedia('(pointer:fine)').matches;""", r"""/* ---- narrator (Piper voice, pre-rendered) ---- */
const nar=(()=>{
  const CU=JSON.parse($('#cues').textContent),a=new Audio();a.preload='auto';
  const st={id:null,on:false,tour:false,ci:-1,raf:0,t:0};
  const btn=$('#nar'),cap=$('#cap'),capt=$('#capt'),bar=$('#capbar b'),ring=$('#nar .ring circle'),tour=$('#tour');
  const PLAY='<path d="M7 4.5v15l12.5-7.5z"/>',PAUSE='<path d="M6.5 4.5h4v15h-4zM13.5 4.5h4v15h-4z"/>';
  const ui=()=>{btn.classList.toggle('on',st.on);btn.setAttribute('aria-pressed',st.on);btn.querySelector('.ic').innerHTML=st.on?PAUSE:PLAY;btn.setAttribute('aria-label',st.on?'Dừng lời dẫn':'Nghe lời dẫn chương này');
    tour.querySelector('.pl svg').innerHTML=st.on&&st.tour?PAUSE:PLAY;tour.querySelector('small').textContent=st.on&&st.tour?'Đang đọc · bấm để dừng':'Lời dẫn khoảng 5 phút · tự lật từng chương';
    cap.classList.toggle('show',st.on);snd.duck(st.on)};
  const show=k=>{const c=CU[st.id];if(!c)return;st.ci=k;const tx=k>=0?c.cues[k][2]:'';
    capt.innerHTML=tx.split(/\s+/).filter(Boolean).map((w,i)=>`<span style="--i:${i}">${w.replace(/[&<>"']/g,m=>'&#'+m.charCodeAt(0)+';')}</span>`).join(' ')};
  const loop=()=>{const c=CU[st.id];if(c){const t=a.currentTime;let k=-1;c.cues.forEach((q,j)=>{if(t>=q[0]-.05)k=j});if(k!==st.ci)show(k);
      const f=Math.min(1,t/(a.duration||c.dur));bar.style.width=(f*100)+'%';ring.style.strokeDashoffset=(150.8*(1-f)).toFixed(1)}
    if(st.on)st.raf=requestAnimationFrame(loop)};
  const load=i=>{const id=ids[i];if(st.id!==id){st.id=id;a.src='audio/'+id+'.mp3';st.ci=-1;capt.textContent=''}$('#capc').textContent=pages[i].dataset.t};
  const play=i=>{clearTimeout(st.t);load(i);st.on=true;ui();a.play().catch(()=>{st.on=false;ui()});cancelAnimationFrame(st.raf);loop()};
  const stop=()=>{clearTimeout(st.t);st.on=false;st.tour=false;a.pause();cancelAnimationFrame(st.raf);ui()};
  a.addEventListener('ended',()=>{if(st.tour&&cur<N-1){st.auto=true;go(cur+1)}else{stop();a.currentTime=0}});
  btn.addEventListener('click',()=>{if(st.on)stop();else play(Math.max(cur,0))});
  tour.addEventListener('click',()=>{if(st.on&&st.tour)return stop();st.tour=true;if(cur>0){go(0)}play(0)});
  return{follow(i){if(!st.on)return;a.pause();clearTimeout(st.t);load(i);a.currentTime=0;show(-1);bar.style.width=0;st.t=setTimeout(()=>play(i),st.auto?650:450);st.auto=false}};
})();

const fine=matchMedia('(pointer:fine)').matches;""")

# search meta: mention narration
rep("""Tông sơn mài đỏ son thẫm và vàng lá, phần đọc nền trắng.">""",
    """Có lời dẫn giọng đọc tiếng Việt theo từng chương kèm phụ đề và nhạc nền. Tông sơn mài đỏ son thẫm và vàng lá, phần đọc nền trắng.">""")

open(p, 'w', encoding='utf-8').write(s)
print('ok')
