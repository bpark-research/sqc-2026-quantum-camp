"""Day 3 강의용 시각화 도우미.

노트북에서 `from qw_viz import show_start_map` 후 `show_start_map(start)`로 사용합니다.
칸 번호(start)가 위치 큐비트 3개의 2진수로 담기는 과정을 버튼으로 보여 줍니다.
JupyterLab과 VS Code에서 동작하며, 추가 패키지가 필요 없습니다.
"""
from IPython.display import HTML, display
import uuid


def show_start_map(n=6):
    """0~7 칸 번호를 받아 칸, 2진수, X 게이트, 측정 문자열을 함께 보여 준다."""
    if not (isinstance(n, int) and 0 <= n < 8):
        n = 6   # 빈칸을 안 채웠거나 범위를 벗어나면 6으로 시작
    u = "s" + uuid.uuid4().hex[:8]
    html = r"""
<style>
#WID{--fg:var(--jp-content-font-color1,var(--vscode-editor-foreground,#222));--mut:var(--jp-content-font-color2,var(--vscode-descriptionForeground,#777));
 font-family:var(--jp-ui-font-family,var(--vscode-font-family,sans-serif));color:var(--fg);max-width:680px}
#WID .bt{display:flex;gap:6px;align-items:center;margin:4px 0 8px;font-size:14px}
#WID .bt button{width:36px;padding:4px 0;border:1px solid #888;border-radius:6px;background:transparent;color:var(--fg);font-size:14px;cursor:pointer}
#WID .bt button.on{background:#D85A30;border-color:#D85A30;color:#fff}
#WID svg text{fill:var(--fg);font-size:14px}
#WID svg text.m{fill:var(--mut);font-size:12px}
#WID .rd{font-size:14px;line-height:1.9}
#WID .rd span.k{display:inline-block;min-width:170px;color:var(--mut)}
#WID code{font-size:14px;padding:1px 6px;border-radius:4px;background:rgba(127,127,127,.15)}
</style>
<div id="WID">
 <div class="bt">start = <span class="bs"></span></div>
 <svg width="100%" viewBox="0 0 680 310"><g class="ring"></g><g class="circ"></g>
  <text class="m" x="150" y="298" text-anchor="middle">8칸 트랙 (칸 번호 = start)</text></svg>
 <div class="rd"></div>
</div>
<script>
(function(){
const R=document.getElementById('WID'),NS='http://www.w3.org/2000/svg';
const ring=R.querySelector('.ring'),circ=R.querySelector('.circ'),bs=R.querySelector('.bs'),rd=R.querySelector('.rd');
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e}
const cells=[];
for(let i=0;i<8;i++){const a=(-90+45*i)*Math.PI/180,x=150+95*Math.cos(a),y=155+95*Math.sin(a);
 const c=el('circle',{cx:x,cy:y,r:22,fill:'rgba(127,127,127,.15)',stroke:'#888','stroke-width':1},ring);
 const t=el('text',{x:x,y:y,'text-anchor':'middle','dominant-baseline':'central'},ring);t.textContent=i;cells.push([c,t]);}
const ly=[60,125,175,225],lab=['q[0] coin','q[1] 1의 자리','q[2] 2의 자리','q[3] 4의 자리'],xs=[],bv=[];
for(let k=0;k<4;k++){const t=el('text',{x:300,y:ly[k],'dominant-baseline':'central',class:k?'':'m'},circ);t.textContent=lab[k];
 el('line',{x1:400,y1:ly[k],x2:k?556:630,y2:ly[k],stroke:'#888','stroke-width':1,'stroke-dasharray':k?'':'4 4'},circ);}
for(let k=1;k<4;k++){const g=el('g',{},circ);
 el('rect',{x:460,y:ly[k]-17,width:34,height:34,rx:4,fill:'#1D9E75'},g);
 const t=el('text',{x:477,y:ly[k],'text-anchor':'middle','dominant-baseline':'central'},g);t.textContent='X';t.style.fill='#fff';xs.push(g);
 el('rect',{x:556,y:ly[k]-17,width:34,height:34,rx:4,fill:'rgba(127,127,127,.25)',stroke:'#888'},circ);
 const mt=el('text',{x:573,y:ly[k],'text-anchor':'middle','dominant-baseline':'central',class:'m'},circ);mt.textContent='측정';
 bv.push(el('text',{x:610,y:ly[k],'dominant-baseline':'central'},circ));}
const nt=el('text',{x:430,y:270,class:'m'},circ);nt.textContent='1인 자리에만 X 게이트';
const btn=[];for(let i=0;i<8;i++){const b=document.createElement('button');b.textContent=i;b.onclick=()=>set(i);bs.appendChild(b);btn.push(b);}
function set(n){const b=[n&1,(n>>1)&1,(n>>2)&1];
 cells.forEach(([c,t],i)=>{c.setAttribute('fill',i===n?'#D85A30':'rgba(127,127,127,.15)');c.setAttribute('stroke',i===n?'#D85A30':'#888');t.style.fill=i===n?'#fff':'';});
 btn.forEach((x,i)=>x.className=i===n?'on':'');
 xs.forEach((g,k)=>g.style.opacity=b[k]?1:0.08);bv.forEach((t,k)=>t.textContent=b[k]);
 const bin=''+b[2]+b[1]+b[0],ms=''+b[0]+b[1]+b[2];
 rd.innerHTML='<div><span class="k">칸 번호 (빈칸)</span><code>start = '+n+'</code></div>'+
 '<div><span class="k">2진수 (4·2·1의 자리)</span><code>'+bin+'</code> = 4×'+b[2]+' + 2×'+b[1]+' + 1×'+b[0]+'</div>'+
 '<div><span class="k">CUDA-Q 측정 문자열</span><code>'+ms+'</code> (q[1] q[2] q[3] 순서)</div>'+
 '<div><span class="k">to_position</span><code>'+ms+'</code> 뒤집기 → <code>'+bin+'</code> → 위치 '+n+(bin===ms?' (앞뒤가 같아 뒤집어도 그대로)':'')+'</div>';}
set(N0);
})();
</script>"""
    display(HTML(html.replace("WID", u).replace("N0", str(int(n)))))


def show_coin_arrows(steps=()):
    """coin 큐비트의 두 진폭을 화살표로 보여 준다. H, S, X, Z 버튼으로 게이트를 걸어 본다.

    화살표 길이의 제곱 = 측정 확률, 화살표 방향 = 위상.
    steps에 게이트 이름을 주면 그 상태에서 시작한다. 예: show_coin_arrows("HS")
    """
    u = "c" + uuid.uuid4().hex[:8]
    init = "".join(g for g in str(steps).upper() if g in "HSXZ")
    html = r"""
<style>
#WID{--fg:var(--jp-content-font-color1,var(--vscode-editor-foreground,#222));--mut:var(--jp-content-font-color2,var(--vscode-descriptionForeground,#777));
 font-family:var(--jp-ui-font-family,var(--vscode-font-family,sans-serif));color:var(--fg);max-width:680px}
#WID .gb{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:4px 0 6px;font-size:14px}
#WID .gb button{padding:4px 12px;border:1px solid #888;border-radius:6px;background:transparent;color:var(--fg);font-size:14px;cursor:pointer}
#WID .gb button.g{min-width:42px;font-family:var(--jp-code-font-family,monospace)}
#WID svg text{fill:var(--fg);font-size:14px}
#WID svg text.m{fill:var(--mut);font-size:12px}
#WID .ro{font-size:14px;line-height:1.9}
#WID .ro span.k{display:inline-block;min-width:90px;color:var(--mut)}
#WID code{font-size:14px;padding:1px 6px;border-radius:4px;background:rgba(127,127,127,.15)}
</style>
<div id="WID">
 <div class="gb">게이트: <button class="g">H</button><button class="g">S</button><button class="g">X</button><button class="g">Z</button>
  <span style="width:10px"></span><button class="rs">처음으로</button><button class="d1">H → H</button><button class="d2">H → S → H</button></div>
 <svg width="100%" viewBox="0 0 680 270"><defs><marker id="WIDah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
  <path d="M2 1L8 5L2 9" fill="none" stroke="#D85A30" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs><g class="clk"></g></svg>
 <div class="ro"></div>
</div>
<script>
(function(){
const R=document.getElementById('WID'),NS='http://www.w3.org/2000/svg',R2=Math.SQRT2,clk=R.querySelector('.clk'),ro=R.querySelector('.ro');
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e}
const C=[[170,115],[510,115]],T=['|0⟩ 왼쪽','|1⟩ 오른쪽'],A=[],B=[],P=[];
C.forEach(([x,y],k)=>{
 el('text',{x:x,y:16,'text-anchor':'middle','dominant-baseline':'central'},clk).textContent=T[k];
 el('circle',{cx:x,cy:y,r:80,fill:'none',stroke:'#888','stroke-width':0.7},clk);
 el('line',{x1:x-80,y1:y,x2:x+80,y2:y,stroke:'#888','stroke-width':0.5,'stroke-dasharray':'3 4'},clk);
 el('line',{x1:x,y1:y-80,x2:x,y2:y+80,stroke:'#888','stroke-width':0.5,'stroke-dasharray':'3 4'},clk);
 el('text',{class:'m',x:x+86,y:y,'dominant-baseline':'central'},clk).textContent='+1';
 el('text',{class:'m',x:x-86,y:y,'text-anchor':'end','dominant-baseline':'central'},clk).textContent='−1';
 el('text',{class:'m',x:x+8,y:y-70,'dominant-baseline':'central'},clk).textContent='+i';
 el('text',{class:'m',x:x+8,y:y+70,'dominant-baseline':'central'},clk).textContent='−i';
 A.push(el('line',{x1:x,y1:y,x2:x,y2:y,stroke:'#D85A30','stroke-width':3,'stroke-linecap':'round','marker-end':'url(#WIDah)'},clk));
 el('circle',{cx:x,cy:y,r:3,fill:'#D85A30'},clk);
 el('rect',{x:x-80,y:212,width:160,height:14,rx:3,fill:'rgba(127,127,127,.2)'},clk);
 B.push(el('rect',{x:x-80,y:212,width:0,height:14,rx:3,fill:'#1D9E75'},clk));
 P.push(el('text',{class:'m',x:x,y:246,'text-anchor':'middle','dominant-baseline':'central'},clk));
});
let s,h;
function f(v){v=Math.round(v*1000)/1000;return Object.is(v,-0)?0:v}
function cs(c){const r=f(c[0]),i=f(c[1]);if(!i)return ''+r;const im=(Math.abs(i)===1?'':Math.abs(i))+'i';if(!r)return (i<0?'−':'')+im;return r+(i<0?' − ':' + ')+im}
function draw(){s.forEach((c,k)=>{const [x,y]=C[k],m=Math.hypot(c[0],c[1]);
 A[k].setAttribute('x2',x+80*c[0]);A[k].setAttribute('y2',y-80*c[1]);A[k].style.opacity=m<1e-6?0:1;
 B[k].setAttribute('width',160*m*m);P[k].textContent='측정 확률 '+Math.round(m*m*100)+'%';});
 ro.innerHTML='<div><span class="k">지금까지</span>'+h.join(' → ')+'</div><div><span class="k">진폭</span>|0⟩ <code>'+cs(s[0])+'</code> &nbsp; |1⟩ <code>'+cs(s[1])+'</code></div>'+
 '<div><span class="k">읽는 법</span>화살표 길이² = 측정 확률, 화살표 방향 = 위상</div>';}
function ap(g){const [a,b]=s;
 if(g==='H')s=[[(a[0]+b[0])/R2,(a[1]+b[1])/R2],[(a[0]-b[0])/R2,(a[1]-b[1])/R2]];
 if(g==='S')s=[a,[-b[1],b[0]]];
 if(g==='X')s=[b,a];
 if(g==='Z')s=[a,[-b[0],-b[1]]];
 h.push(g);draw();}
function rs(){s=[[1,0],[0,0]];h=['|0⟩'];draw()}
function demo(q){rs();q.split('').forEach(ap)}
R.querySelectorAll('button.g').forEach(b=>b.addEventListener('click',()=>ap(b.textContent)));
R.querySelector('.rs').addEventListener('click',rs);
R.querySelector('.d1').addEventListener('click',()=>demo('HH'));
R.querySelector('.d2').addEventListener('click',()=>demo('HSH'));
demo('INIT');
})();
</script>"""
    display(HTML(html.replace("WID", u).replace("'INIT'", "'" + init + "'")))


# ---------------------------------------------------------------- Part 2 그림
_BASE_CSS = r"""
#WID{--fg:var(--jp-content-font-color1,var(--vscode-editor-foreground,#222));--mut:var(--jp-content-font-color2,var(--vscode-descriptionForeground,#777));
 font-family:var(--jp-ui-font-family,var(--vscode-font-family,sans-serif));color:var(--fg);max-width:680px}
#WID .bt{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:4px 0 6px;font-size:14px}
#WID .bt button{padding:4px 10px;min-width:34px;border:1px solid #888;border-radius:6px;background:transparent;color:var(--fg);font-size:14px;cursor:pointer}
#WID .bt button.on{background:#D85A30;border-color:#D85A30;color:#fff}
#WID svg text{fill:var(--fg);font-size:14px}
#WID svg text.m{fill:var(--mut);font-size:12px}
#WID .ro{font-size:14px;line-height:1.8}
#WID .ro span.k{display:inline-block;min-width:110px;color:var(--mut)}
#WID code{font-size:14px;padding:1px 6px;border-radius:4px;background:rgba(127,127,127,.15)}
"""


def _show(prefix, css, body, script, subs=None):
    u = prefix + uuid.uuid4().hex[:8]
    html = "<style>" + _BASE_CSS + css + "</style><div id=\"WID\">" + body + "</div><script>(function(){\n" \
        + "const R=document.getElementById('WID'),NS='http://www.w3.org/2000/svg';\n" \
        + "function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e}\n" \
        + script + "\n})();</script>"
    html = html.replace("WID", u)
    for k, v in (subs or {}).items():
        html = html.replace(k, v)
    display(HTML(html))


def show_increment(pos=1, coin=1):
    """+1 회로를 한 단계씩 따라간다. '틀린 순서'로 바꾸면 낮은 자리부터 처리했을 때 왜 틀리는지 보인다."""
    pos = pos if isinstance(pos, int) and 0 <= pos < 8 else 1
    body = r"""
<div class="bt">칸: <span class="ps"></span></div>
<div class="bt">coin: <button class="c0">0 (왼쪽)</button><button class="c1">1 (오른쪽)</button>
 <span style="width:10px"></span>순서: <button class="o1">높은 자리부터 (노트북)</button><button class="o2">낮은 자리부터 (틀린 방법)</button></div>
<div class="bt"><button class="nx">다음 단계 ▶</button><button class="al">전체 보기</button><button class="rs">처음부터</button></div>
<svg width="100%" viewBox="0 0 680 300"><g class="g"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),ro=R.querySelector('.ro');
let P=POS0,C=COIN0,ORD=1,REV=0;
const ps=R.querySelector('.ps'),pb=[];
for(let i=0;i<8;i++){const b=document.createElement('button');b.textContent=i;b.onclick=()=>{P=i;REV=0;draw()};ps.appendChild(b);pb.push(b)}
R.querySelector('.c0').onclick=()=>{C=0;REV=0;draw()};R.querySelector('.c1').onclick=()=>{C=1;REV=0;draw()};
R.querySelector('.o1').onclick=()=>{ORD=1;REV=0;draw()};R.querySelector('.o2').onclick=()=>{ORD=2;REV=0;draw()};
R.querySelector('.nx').onclick=()=>{REV=Math.min(3,REV+1);draw()};R.querySelector('.al').onclick=()=>{REV=3;draw()};R.querySelector('.rs').onclick=()=>{REV=0;draw()};
const RY=[70,120,170,220],LB=['q[0] coin','q[1] 1의 자리','q[2] 2의 자리','q[3] 4의 자리'],SX=[175,325,475,625],GX=[250,400,550],NM=['','1의 자리','2의 자리','4의 자리'];
function pv(b){return b[1]+2*b[2]+4*b[3]}
function draw(){
 g.innerHTML='';pb.forEach((b,i)=>b.className=i===P?'on':'');
 R.querySelector('.c0').classList.toggle('on',C===0);R.querySelector('.c1').classList.toggle('on',C===1);
 R.querySelector('.o1').classList.toggle('on',ORD===1);R.querySelector('.o2').classList.toggle('on',ORD===2);
 const tg=ORD===1?[3,2,1]:[1,2,3];
 let st=[[C,P&1,(P>>1)&1,(P>>2)&1]],fired=[];
 tg.forEach(t=>{const b=st[st.length-1].slice();let ok=true;for(let j=0;j<t;j++)if(!b[j])ok=false;if(ok)b[t]^=1;fired.push(ok);st.push(b)});
 LB.forEach((l,k)=>{el('text',{x:10,y:RY[k],'dominant-baseline':'central',class:k?'':'m'},g).textContent=l;
  el('line',{x1:150,y1:RY[k],x2:650,y2:RY[k],stroke:'#888','stroke-width':0.6},g)});
 tg.forEach((t,i)=>{const on=i<REV,x=GX[i],op=on?1:0.25,col=on?(fired[i]?'#1D9E75':'#888'):'#888';
  const gg=el('g',{opacity:op},g);
  el('line',{x1:x,y1:RY[0],x2:x,y2:RY[t],stroke:col,'stroke-width':1.5},gg);
  for(let j=0;j<t;j++)el('circle',{cx:x,cy:RY[j],r:5,fill:col},gg);
  el('rect',{x:x-15,y:RY[t]-15,width:30,height:30,rx:4,fill:on&&fired[i]?'#1D9E75':'rgba(127,127,127,.25)',stroke:col},gg);
  const tx=el('text',{x:x,y:RY[t],'text-anchor':'middle','dominant-baseline':'central'},gg);tx.textContent='X';if(on&&fired[i])tx.style.fill='#fff';
  el('text',{x:x,y:30,'text-anchor':'middle',class:'m'},gg).textContent=(i+1)+'. '+NM[t];});
 st.forEach((b,s)=>{const vis=s<=REV,x=SX[s];
  b.forEach((v,k)=>{if(!vis)return;const ch=s>0&&st[s-1][k]!==v;
   el('rect',{x:x-13,y:RY[k]-13,width:26,height:26,rx:13,fill:ch?'#D85A30':'rgba(127,127,127,.15)',stroke:ch?'#D85A30':'#888'},g);
   const t=el('text',{x:x,y:RY[k],'text-anchor':'middle','dominant-baseline':'central'},g);t.textContent=v;if(ch)t.style.fill='#fff'});
  if(vis)el('text',{x:x,y:262,'text-anchor':'middle'},g).textContent='칸 '+pv(b);});
 const fin=pv(st[3]),want=C?(P+1)%8:P;
 let msg='';
 if(REV===0)msg='<b>다음 단계 ▶</b>를 눌러 제어-X를 하나씩 적용해 보세요. 초록 = 조건이 맞아 뒤집음, 회색 = 조건이 안 맞아 그대로';
 else{const i=REV-1,t=tg[i],need=[];for(let j=0;j<t;j++)need.push(j?'q['+j+']':'coin');
  msg=(i+1)+'단계: '+(need.length===1?need[0]+'이 1이면':need.join(', ')+'이 모두 1이면')+' q['+t+']('+NM[t]+')를 뒤집기 → '+(fired[i]?'<b>조건 맞음, 뒤집음</b>':'조건 안 맞음, 그대로');}
 let res='';
 if(REV===3){res='<div><span class="k">결과</span>칸 '+P+' → 칸 '+fin+(C?' (원하는 답: 칸 '+want+')':' (coin이 0이라 움직이지 않아야 함)')+
  (fin===want?' &nbsp;<b>맞음</b>':' &nbsp;<b style="color:#D85A30">틀림!</b> 낮은 자리를 먼저 바꾸는 바람에 윗자리가 본 조건이 달라졌습니다')+'</div>';}
 ro.innerHTML='<div><span class="k">지금</span>'+msg+'</div>'+res;
}
draw();"""
    _show("i", "", body, script, {"POS0": str(pos), "COIN0": "1" if coin else "0"})


def show_mirror(start=5):
    """거울 트릭: 비트 모두 뒤집기 → +1 → 다시 뒤집기 = −1 을 원형 트랙 위에서 보여 준다."""
    start = start if isinstance(start, int) and 0 <= start < 8 else 5
    body = r"""
<div class="bt">시작 칸: <span class="ps"></span></div>
<div class="bt"><button class="nx">다음 단계 ▶</button><button class="rs">처음부터</button></div>
<svg width="100%" viewBox="0 0 680 320"><defs><marker id="WIDa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M2 1L8 5L2 9" fill="none" stroke="#D85A30" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs><g class="g"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),ro=R.querySelector('.ro'),ps=R.querySelector('.ps'),pb=[];
let S=START0,K=0;
for(let i=0;i<8;i++){const b=document.createElement('button');b.textContent=i;b.onclick=()=>{S=i;K=0;draw()};ps.appendChild(b);pb.push(b)}
R.querySelector('.nx').onclick=()=>{K=Math.min(3,K+1);draw()};R.querySelector('.rs').onclick=()=>{K=0;draw()};
const CX=200,CY=150,RR=105;
function xy(i,r){const a=(-90+22.5+45*i)*Math.PI/180;return [CX+(r||RR)*Math.cos(a),CY+(r||RR)*Math.sin(a)]}
function b3(n){return ''+((n>>2)&1)+((n>>1)&1)+(n&1)}
const LBL=['출발','① 비트 모두 뒤집기 (거울로)','② +1 (거울 속에서 오른쪽 한 칸)','③ 다시 뒤집기 (거울 밖으로)'];
function draw(){
 g.innerHTML='';pb.forEach((b,i)=>b.className=i===S?'on':'');
 const seq=[S,7-S,(8-S)%8,(S+7)%8];
 el('line',{x1:CX,y1:CY-RR-30,x2:CX,y2:CY+RR+30,stroke:'#888','stroke-width':1,'stroke-dasharray':'5 5'},g);
 el('text',{x:CX,y:CY+RR+46,'text-anchor':'middle',class:'m'},g).textContent='거울 (비트 뒤집기 = 7 − 칸)';
 for(let i=0;i<8;i++){const [x,y]=xy(i),cur=i===seq[K],vis=seq.slice(0,K).includes(i);
  el('circle',{cx:x,cy:y,r:20,fill:cur?'#D85A30':(vis?'rgba(216,90,48,.25)':'rgba(127,127,127,.15)'),stroke:cur||vis?'#D85A30':'#888'},g);
  const t=el('text',{x:x,y:y,'text-anchor':'middle','dominant-baseline':'central'},g);t.textContent=i;if(cur)t.style.fill='#fff';}
 for(let k=1;k<=K;k++){const [x1,y1]=xy(seq[k-1],RR-26),[x2,y2]=xy(seq[k],RR-26);
  if(k===2){const [a1,b1]=xy(seq[1],RR+28),[a2,b2]=xy(seq[2],RR+28);
   el('path',{d:'M'+a1+' '+b1+' Q '+((a1+a2)/2+(a1+a2-2*CX)*0.25)+' '+((b1+b2)/2+(b1+b2-2*CY)*0.25)+' '+a2+' '+b2,fill:'none',stroke:'#D85A30','stroke-width':2,'marker-end':'url(#WIDa)'},g)}
  else el('line',{x1:x1,y1:y1,x2:x2,y2:y2,stroke:'#D85A30','stroke-width':2,'stroke-dasharray':'6 4','marker-end':'url(#WIDa)'},g);}
 const tx=430;
 for(let k=0;k<4;k++){const y=70+k*50,on=k<=K;
  el('text',{x:tx,y:y,class:on?'':'m',opacity:on?1:0.4},g).textContent=LBL[k];
  el('text',{x:tx,y:y+20,class:'m',opacity:on?1:0.4},g).textContent='칸 '+seq[k]+'  ('+b3(seq[k])+')';}
 ro.innerHTML=K<3?'<div><span class="k">지금</span>'+LBL[K]+': 칸 '+seq[K]+' <code>'+b3(seq[K])+'</code>. <b>다음 단계 ▶</b>를 눌러 보세요</div>':
  '<div><span class="k">결과</span>칸 '+S+' → 칸 '+seq[3]+' = '+S+' − 1'+(S===0?' (원형 트랙이라 0 − 1 = 7)':'')+'. 거울 속에서 오른쪽 한 칸은 거울 밖에서 왼쪽 한 칸입니다</div>';
}
draw();"""
    _show("m", "", body, script, {"START0": str(start)})


def show_walk_paths(target=5):
    """4번 칸, coin |0⟩에서 3걸음. 고른 칸에 도착하는 모든 길과 그 화살표(+/−)를 보여 준다.

    같은 칸에 '같은 쪽에서 들어온' 길끼리 화살표가 더해진다 (마지막 coin이 같은 길끼리).
    target : 처음에 보여 줄 도착 칸 (1, 3, 5, 7). 0이면 8개 길을 모두 보여 준다.
    """
    target = target if target in (0, 1, 3, 5, 7) else 5
    body = r"""
<div class="bt">3걸음 뒤 도착 칸: <button data-t="1">1</button><button data-t="3">3</button><button data-t="5">5</button><button data-t="7">7</button><span style="width:10px"></span><button data-t="0">8개 모두 보기</button></div>
<svg width="100%" viewBox="0 0 680 320"><g class="g"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),ro=R.querySelector('.ro'),tb=[...R.querySelectorAll('button[data-t]')];
let T=TARGET0;
tb.forEach(b=>b.onclick=()=>{T=+b.dataset.t;draw()});
const X=p=>100+(p-1)*80,Y=t=>40+t*70;
const paths=[];for(let m=0;m<8;m++){const d=[(m>>2)&1,(m>>1)&1,m&1];let p=4,pos=[4],sg=1,prev=0;
 d.forEach(c=>{if(prev===1&&c===1)sg=-sg;prev=c;p+=c?1:-1;pos.push(p)});paths.push({d,pos,sg,end:p,last:d[2]})}
function draw(){
 g.innerHTML='';tb.forEach(b=>b.className=+b.dataset.t===T?'on':'');
 for(let t=0;t<4;t++)el('text',{x:20,y:Y(t),'dominant-baseline':'central',class:'m'},g).textContent=t+'걸음';
 for(let t=0;t<3;t++)for(let p=4-t;p<=4+t;p+=2)for(const q of[p-1,p+1])el('line',{x1:X(p),y1:Y(t),x2:X(q),y2:Y(t+1),stroke:'#888','stroke-width':0.6,opacity:0.5},g);
 const ALL=T===0,sel=ALL?paths:paths.filter(o=>o.end===T);
 sel.forEach((o,k)=>{const off=(k-(sel.length-1)/2)*(ALL?3.5:6);
  el('polyline',{points:o.pos.map((p,t)=>(X(p)+off)+','+Y(t)).join(' '),fill:'none',stroke:o.sg>0?'#D85A30':'#378ADD','stroke-width':3,'stroke-dasharray':o.sg>0?'':'7 5','stroke-linejoin':'round',opacity:0.9},g)});
 for(let t=0;t<4;t++)for(let p=4-t;p<=4+t;p+=2){const hit=t===3&&p===T;
  el('circle',{cx:X(p),cy:Y(t),r:hit?15:11,fill:hit?'#D85A30':'var(--jp-layout-color1,var(--vscode-editor-background,#fff))',stroke:'#888'},g);
  const tx=el('text',{x:X(p),y:Y(t),'text-anchor':'middle','dominant-baseline':'central',class:hit?'':'m'},g);tx.textContent=p;if(hit)tx.style.fill='#fff';
  let nc=1;for(let j=0;j<(t+p-4)/2;j++)nc=nc*(t-j)/(j+1);
  const ct=el('text',{x:X(p)+20,y:Y(t)-14,class:'m'},g);ct.textContent='길 '+nc;ct.style.fill='#378ADD';}
 const q={},c={};paths.forEach(o=>{c[o.end]=(c[o.end]||0)+1;q[o.end]=q[o.end]||[0,0];q[o.end][o.last]+=o.sg});
 [1,3,5,7].forEach(p=>{const pr=(q[p][0]**2+q[p][1]**2)/8;el('text',{x:X(p),y:Y(3)+38,'text-anchor':'middle'},g).textContent=(pr*100)+'%';
  el('text',{x:X(p),y:Y(3)+56,'text-anchor':'middle',class:'m'},g).textContent='고전 '+(c[p]/8*100)+'%'});
 const mv=o=>o.d.map(x=>x?'→':'←').join(' ');
 if(ALL){let h='<div><span class="k">8개 길</span>'+[1,3,5,7].map(p=>'칸 '+p+': '+paths.filter(o=>o.end===p).map(mv).join(', ')).join(' &nbsp;|&nbsp; ')+'</div>';
  h+='<div><span class="k">길의 수</span>동그라미 옆 파란 숫자 = 그 칸까지 오는 길의 수. 바로 위 두 칸의 수를 더하면 됩니다 (파스칼 삼각형). 3걸음 줄: 1 + 3 + 3 + 1 = 8</div>';
  h+='<div><span class="k">왜 선이 적어 보이나</span>이 그림은 갈림길 지도라서, 같은 구간을 지나는 길은 선이 겹칩니다. 지금은 겹친 선을 살짝 비켜 그렸습니다</div>';
  ro.innerHTML=h;return;}
 const chip=s=>'<code style="color:'+(s>0?'#D85A30':'#378ADD')+'">'+(s>0?'+':'−')+'</code>';
 let h='<div><span class="k">읽는 법</span>길 하나에 화살표 하나(+ 실선, − 점선). 오른쪽으로 연달아 걸을 때마다(→ →) 화살표가 뒤집힙니다 (H의 − 부호)</div>';
 let tot=0;
 [[1,'왼쪽에서 들어온 길 (마지막 걸음 →)'],[0,'오른쪽에서 들어온 길 (마지막 걸음 ←)']].forEach(([L,name])=>{
  const ps=sel.filter(o=>o.last===L);if(!ps.length)return;const s=ps.reduce((a,o)=>a+o.sg,0),pr=s*s/8;tot+=pr;
  h+='<div><span class="k">'+name+'</span>'+ps.map(o=>mv(o)+' '+chip(o.sg)).join(' &nbsp; ')+
   ' &nbsp;⇒ 합 '+(s>0?'+':s<0?'−':'')+Math.abs(s)+(s===0?' → <b>지워짐 (0%)</b>':' → '+s*s+'/8 = '+(pr*100)+'%')+'</div>'});
 h+='<div><span class="k">이 칸의 확률</span><b>'+(tot*100)+'%</b> &nbsp; (고전이라면 길 '+sel.length+'개 / 8 = '+(sel.length/8*100)+'%)</div>';
 h+='<div><span class="k">규칙</span>같은 칸에, 같은 쪽에서 들어온 길끼리만 화살표가 더해집니다</div>';
 ro.innerHTML=h;
}
draw();"""
    _show("w", "", body, script, {"TARGET0": str(target)})


# ---------------------------------------------------------------- Part 3 그림
def show_walk_explorer(steps=14, phase=90, coin="phase"):
    """32칸 트랙, 16번 칸 출발 양자 보행을 걸음 슬라이더와 동전 위상 다이얼로 탐색한다.

    steps : 처음 보여 줄 걸음 수 (0 ~ 25)
    phase : 시작 동전 (|0⟩ + e^{iφ}|1⟩)/√2 의 φ (도). 0 = H만(sym=2), 90 = H+S(sym=1)
    coin  : "phase" 이면 위 위상 동전, "zero" 이면 |0⟩ 동전(sym=0)으로 시작
    고전 랜덤 워크 막대를 회색으로 겹쳐 그려 비교한다.
    """
    steps = int(steps) if isinstance(steps, (int, float)) and 0 <= steps <= 25 else 14
    phase = int(phase) % 360 if isinstance(phase, (int, float)) else 90
    body = r"""
<div class="bt">걸음 <input class="sl" type="range" min="0" max="25" step="1" style="width:260px"> <b class="sv"></b>
 <label style="margin-left:12px"><input class="cl" type="checkbox" checked> 고전 같이 보기</label></div>
<div class="bt">시작 동전: <button class="z">|0⟩ (sym=0)</button><button class="h">H만 φ=0° (sym=2)</button><button class="hs">H+S φ=90° (sym=1)</button></div>
<div class="bt">위상 φ <input class="ph" type="range" min="0" max="360" step="15" style="width:260px"> <b class="pv"></b></div>
<svg width="100%" viewBox="0 0 680 270"><g class="g"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),ro=R.querySelector('.ro'),sl=R.querySelector('.sl'),ph=R.querySelector('.ph'),cl=R.querySelector('.cl');
let T=STEPS0,PH=PHASE0,ZERO=ZERO0;sl.value=T;ph.value=PH;
sl.oninput=()=>{T=+sl.value;draw()};ph.oninput=()=>{PH=+ph.value;ZERO=false;draw()};cl.onchange=()=>draw();
R.querySelector('.z').onclick=()=>{ZERO=true;draw()};R.querySelector('.h').onclick=()=>{ZERO=false;PH=0;ph.value=0;draw()};R.querySelector('.hs').onclick=()=>{ZERO=false;PH=90;ph.value=90;draw()};
const N=32,S=16,r2=Math.SQRT2;
function qwalk(T){let a0r=new Float64Array(N),a0i=new Float64Array(N),a1r=new Float64Array(N),a1i=new Float64Array(N);
 if(ZERO){a0r[S]=1}else{const p=PH*Math.PI/180;a0r[S]=1/r2;a1r[S]=Math.cos(p)/r2;a1i[S]=Math.sin(p)/r2}
 for(let t=0;t<T;t++){const b0r=new Float64Array(N),b0i=new Float64Array(N),b1r=new Float64Array(N),b1i=new Float64Array(N);
  for(let x=0;x<N;x++){const c0r=(a0r[x]+a1r[x])/r2,c0i=(a0i[x]+a1i[x])/r2,c1r=(a0r[x]-a1r[x])/r2,c1i=(a0i[x]-a1i[x])/r2;
   const xl=(x+N-1)%N,xr=(x+1)%N;b0r[xl]+=c0r;b0i[xl]+=c0i;b1r[xr]+=c1r;b1i[xr]+=c1i}
  a0r=b0r;a0i=b0i;a1r=b1r;a1i=b1i}
 const p=new Float64Array(N);for(let x=0;x<N;x++)p[x]=a0r[x]**2+a0i[x]**2+a1r[x]**2+a1i[x]**2;return p}
function cwalk(T){let p=new Float64Array(N);p[S]=1;for(let t=0;t<T;t++){const q=new Float64Array(N);for(let x=0;x<N;x++){q[(x+1)%N]+=p[x]/2;q[(x+N-1)%N]+=p[x]/2}p=q}return p}
function draw(){
 sl.value=T;R.querySelector('.sv').textContent=T;R.querySelector('.pv').textContent=ZERO?'(|0⟩ 동전이라 위상 없음)':PH+'°';
 R.querySelector('.z').classList.toggle('on',ZERO);R.querySelector('.h').classList.toggle('on',!ZERO&&PH===0);R.querySelector('.hs').classList.toggle('on',!ZERO&&PH===90);
 ph.style.opacity=ZERO?0.4:1;
 const q=qwalk(T),c=cwalk(T),showC=cl.checked;
 let mx=0;for(let x=0;x<N;x++)mx=Math.max(mx,q[x],showC?c[x]:0);mx=Math.max(0.1,Math.ceil(mx*10)/10);
 g.innerHTML='';const X0=50,W=600,H=190,Y0=20,bw=W/N;
 for(let k=0;k<=4;k++){const y=Y0+H-H*k/4;el('line',{x1:X0,y1:y,x2:X0+W,y2:y,stroke:'#888','stroke-width':0.3},g);
  el('text',{x:X0-6,y:y,'text-anchor':'end','dominant-baseline':'central',class:'m'},g).textContent=Math.round(mx*k/4*100)+'%'}
 for(let x=0;x<N;x++){const d=x-S,bx=X0+x*bw;
  if(q[x]>1e-9)el('rect',{x:bx+1,y:Y0+H-H*q[x]/mx,width:bw-2,height:H*q[x]/mx,fill:'#4C72B0'},g);
  if(showC&&c[x]>1e-9)el('rect',{x:bx+bw*0.25,y:Y0+H-H*c[x]/mx,width:bw*0.5,height:H*c[x]/mx,fill:'none',stroke:'#888','stroke-width':1.5},g);
  if(d%4===0)el('text',{x:bx+bw/2,y:Y0+H+16,'text-anchor':'middle',class:'m'},g).textContent=d;}
 el('text',{x:X0+W/2,y:Y0+H+36,'text-anchor':'middle',class:'m'},g).textContent='출발점에서의 거리 (파란 막대 = 양자, 회색 테두리 = 고전)';
 let L=0,Rr=0,sq=0,sc=0;for(let x=0;x<N;x++){const d=x-S;if(d<0)L+=q[x];if(d>0)Rr+=q[x];sq+=q[x]*d*d;sc+=c[x]*d*d}
 const pc=v=>(v*100).toFixed(1)+'%';
 ro.innerHTML='<div><span class="k">양자</span>왼쪽 '+pc(L)+' · 가운데 '+pc(q[S])+' · 오른쪽 '+pc(Rr)+'</div>'+
  '<div><span class="k">고전</span>가운데 '+pc(c[S])+'</div>'+
  '<div><span class="k">퍼짐 σ</span>양자 '+Math.sqrt(sq).toFixed(2)+' 칸 &nbsp; 고전 '+Math.sqrt(sc).toFixed(2)+' 칸'+(T>0?' &nbsp; (양자가 '+(Math.sqrt(sq)/Math.sqrt(sc)).toFixed(1)+'배)':'')+'</div>'+
  (T>16?'<div><span class="k">주의</span>32칸 원형 트랙이라 16걸음이 넘으면 양 끝이 반대편에서 만나 다시 겹칩니다</div>':'');
}
draw();"""
    _show("e", "", body, script, {"STEPS0": str(steps), "PHASE0": str(phase), "ZERO0": "true" if coin == "zero" else "false"})


def show_arrow_sum(steps=10, target=0):
    """도착 칸 하나에 오는 모든 길의 화살표를 머리에서 꼬리로 이어 붙여 보여 준다 (H+S 동전, sym=1).

    steps  : 걸음 수 (2 ~ 12)
    target : 출발점에서의 거리 (−steps ~ +steps, steps와 홀짝이 같아야 함)
    같은 쪽에서 들어온 길(마지막 coin이 같은 길)끼리 따로 이어 붙인다.
    """
    steps = int(steps) if isinstance(steps, (int, float)) and 2 <= steps <= 12 else 10
    target = int(target) if isinstance(target, (int, float)) else 0
    if abs(target) > steps or (target - steps) % 2: target = steps % 2
    body = r"""
<div class="bt">걸음 <input class="sl" type="range" min="2" max="12" step="1" style="width:200px"> <b class="sv"></b></div>
<div class="bt">도착 칸 (출발점에서의 거리): <span class="tb"></span></div>
<svg width="100%" viewBox="0 0 680 400"><defs><marker id="WIDa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
<path d="M2 1L8 5L2 9" fill="none" stroke="#D85A30" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs><g class="g"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),ro=R.querySelector('.ro'),sl=R.querySelector('.sl'),tb=R.querySelector('.tb');
let T=STEPS0,D=TARGET0;sl.value=T;
sl.oninput=()=>{T=+sl.value;if(Math.abs(D)>T||(D-T)%2!==0)D=(T%2);draw()};
const r2=Math.SQRT2;
function paths(T){ // 각 길: 시작 coin 성분 c0 (0: 1/√2, 1: i/√2), 이동 d1..dT, 진폭 = 성분 × Π H[d_t, d_{t-1}] / √2^T
 const out=[];const m=1/Math.pow(r2,T+1);
 for(let c0=0;c0<2;c0++)for(let k=0;k<(1<<T);k++){let prev=c0,s=1,pos=0;
  for(let t=0;t<T;t++){const d=(k>>(T-1-t))&1;if(prev===1&&d===1)s=-s;prev=d;pos+=d?1:-1}
  const re=c0===0?s*m:0,im=c0===1?s*m:0;out.push({pos,last:prev,re,im})}
 return out}
function binom(n,k){if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-k+i)/i;return r}
function draw(){
 sl.value=T;R.querySelector('.sv').textContent=T;
 tb.innerHTML='';for(let d=-T;d<=T;d+=2){const b=document.createElement('button');b.textContent=(d>0?'+':'')+d;if(d===D)b.className='on';b.onclick=()=>{D=d;draw()};tb.appendChild(b)}
 const P=paths(T),sel=P.filter(o=>o.pos===D);
 // 전체 분포 (작은 막대)
 const dist={};P.forEach(o=>{dist[o.pos]=dist[o.pos]||[[0,0],[0,0]];const a=dist[o.pos][o.last];a[0]+=o.re;a[1]+=o.im});
 const prob=d=>{const a=dist[d];return a?a[0][0]**2+a[0][1]**2+a[1][0]**2+a[1][1]**2:0};
 g.innerHTML='';
 let mx=0;for(let d=-T;d<=T;d+=2)mx=Math.max(mx,prob(d));
 const bw=Math.min(40,600/(T+1));
 for(let d=-T,i=0;d<=T;d+=2,i++){const x=340+(d/2)*bw-bw/2,h=70*prob(d)/mx;
  el('rect',{x:x+2,y:90-h,width:bw-4,height:h,fill:d===D?'#D85A30':'#4C72B0',opacity:d===D?1:0.6},g);
  if(T<=8||d%4===0)el('text',{x:x+bw/2,y:104,'text-anchor':'middle',class:'m'},g).textContent=d;}
 el('text',{x:340,y:12,'text-anchor':'middle',class:'m'},g).textContent=T+'걸음 뒤 확률 분포 (주황 = 고른 칸)';
 // 두 사슬: 마지막 coin 1 = 왼쪽에서 들어옴, 0 = 오른쪽에서 들어옴
 const groups=[[1,'왼쪽에서 들어온 길'],[0,'오른쪽에서 들어온 길']].map(([L,name])=>{const ps=sel.filter(o=>o.last===L);
  const pts=[[0,0]];let x=0,y=0;ps.forEach(o=>{x+=o.re;y+=o.im;pts.push([x,y])});return {name,ps,pts,sx:x,sy:y}});
 let ext=1e-9;groups.forEach(G=>G.pts.forEach(([x,y])=>{ext=Math.max(ext,Math.abs(x),Math.abs(y))}));
 const sc=120/ext;
 groups.forEach((G,i)=>{const cx=170+i*340,cy=255;
  el('text',{x:cx,y:125,'text-anchor':'middle'},g).textContent=G.name+' ('+G.ps.length+'개)';
  el('line',{x1:cx-140,y1:cy,x2:cx+140,y2:cy,stroke:'#888','stroke-width':0.4,'stroke-dasharray':'3 4'},g);
  el('line',{x1:cx,y1:cy-125,x2:cx,y2:cy+125,stroke:'#888','stroke-width':0.4,'stroke-dasharray':'3 4'},g);
  if(G.ps.length)el('polyline',{points:G.pts.map(([x,y])=>(cx+x*sc)+','+(cy-y*sc)).join(' '),fill:'none',stroke:'#378ADD','stroke-width':1.2,opacity:0.85},g);
  el('circle',{cx:cx,cy:cy,r:3,fill:'#888'},g);
  const L2=G.sx**2+G.sy**2;
  if(L2>1e-12)el('line',{x1:cx,y1:cy,x2:cx+G.sx*sc,y2:cy-G.sy*sc,stroke:'#D85A30','stroke-width':3,'marker-end':'url(#WIDa)'},g);
  else el('circle',{cx:cx,cy:cy,r:7,fill:'none',stroke:'#D85A30','stroke-width':2},g);
  G.L2=L2;});
 const p=groups[0].L2+groups[1].L2,k=(D+T)/2,cp=binom(T,k)/Math.pow(2,T);
 const pc=v=>(v*100).toFixed(1)+'%';
 ro.innerHTML='<div><span class="k">읽는 법</span>파란 선 = 길 하나하나의 화살표를 머리에서 꼬리로 이어 붙인 것, 주황 화살표 = 다 더한 결과(출발 → 끝)</div>'+
  '<div><span class="k">이 칸</span>길 '+sel.length+'개 (시작 동전의 두 성분 포함) &nbsp; 왼쪽에서 들어온 합² '+pc(groups[0].L2)+' + 오른쪽에서 들어온 합² '+pc(groups[1].L2)+' = <b>'+pc(p)+'</b></div>'+
  '<div><span class="k">고전이라면</span>'+pc(cp)+' &nbsp;(길 '+binom(T,k)+'개 / '+Math.pow(2,T)+')</div>';
}
draw();"""
    _show("a", "", body, script, {"STEPS0": str(steps), "TARGET0": str(target)})
