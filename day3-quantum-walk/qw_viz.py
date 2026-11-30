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
def show_walk_explorer(steps=14, phase=90, coin="phase", n_pos=5):
    """원형 트랙(기본 32칸) 가운데에서 출발하는 양자 보행을 걸음 슬라이더와 동전 위상 다이얼로 탐색한다.

    steps : 처음 보여 줄 걸음 수 (0 ~ 25)
    phase : 시작 동전 (|0⟩ + e^{iφ}|1⟩)/√2 의 φ (도). 0 = H만(sym=2), 90 = H+S(sym=1)
    coin  : "phase" 이면 위 위상 동전, "zero" 이면 |0⟩ 동전(sym=0)으로 시작
    n_pos : 위치 큐비트 수 (3 → 8칸, 4 → 16칸, 5 → 32칸, 6 → 64칸). 그림에서 버튼으로도 바꿀 수 있음
    고전 랜덤 워크 막대를 회색으로 겹쳐 그려 비교한다.
    """
    n_pos = n_pos if n_pos in (3, 4, 5, 6) else 5
    steps = int(steps) if isinstance(steps, (int, float)) and 0 <= steps <= 40 else 14
    phase = int(phase) % 360 if isinstance(phase, (int, float)) else 90
    body = r"""
<div class="bt">걸음 <input class="sl" type="range" min="0" max="40" step="1" style="width:260px"> <b class="sv"></b>
 <label style="margin-left:12px"><input class="cl" type="checkbox" checked> 고전 같이 보기</label></div>
<div class="bt">트랙: <button class="tk" data-n="3">8칸</button><button class="tk" data-n="4">16칸</button><button class="tk" data-n="5">32칸</button><button class="tk" data-n="6">64칸</button></div>
<div class="bt">시작 동전: <button class="z">|0⟩ (sym=0)</button><button class="h">H만 φ=0° (sym=2)</button><button class="hs">H+S φ=90° (sym=1)</button></div>
<div class="bt">위상 φ <input class="ph" type="range" min="0" max="360" step="15" style="width:260px"> <b class="pv"></b></div>
<svg width="100%" viewBox="0 0 680 270"><g class="g"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),ro=R.querySelector('.ro'),sl=R.querySelector('.sl'),ph=R.querySelector('.ph'),cl=R.querySelector('.cl');
let T=STEPS0,PH=PHASE0,ZERO=ZERO0,NP=NPOS0;sl.value=T;ph.value=PH;
R.querySelectorAll('.tk').forEach(b=>b.onclick=()=>{NP=+b.dataset.n;draw()});
sl.oninput=()=>{T=+sl.value;draw()};ph.oninput=()=>{PH=+ph.value;ZERO=false;draw()};cl.onchange=()=>draw();
R.querySelector('.z').onclick=()=>{ZERO=true;draw()};R.querySelector('.h').onclick=()=>{ZERO=false;PH=0;ph.value=0;draw()};R.querySelector('.hs').onclick=()=>{ZERO=false;PH=90;ph.value=90;draw()};
const r2=Math.SQRT2;let N=32,S=16;
function qwalk(T){let a0r=new Float64Array(N),a0i=new Float64Array(N),a1r=new Float64Array(N),a1i=new Float64Array(N);
 if(ZERO){a0r[S]=1}else{const p=PH*Math.PI/180;a0r[S]=1/r2;a1r[S]=Math.cos(p)/r2;a1i[S]=Math.sin(p)/r2}
 for(let t=0;t<T;t++){const b0r=new Float64Array(N),b0i=new Float64Array(N),b1r=new Float64Array(N),b1i=new Float64Array(N);
  for(let x=0;x<N;x++){const c0r=(a0r[x]+a1r[x])/r2,c0i=(a0i[x]+a1i[x])/r2,c1r=(a0r[x]-a1r[x])/r2,c1i=(a0i[x]-a1i[x])/r2;
   const xl=(x+N-1)%N,xr=(x+1)%N;b0r[xl]+=c0r;b0i[xl]+=c0i;b1r[xr]+=c1r;b1i[xr]+=c1i}
  a0r=b0r;a0i=b0i;a1r=b1r;a1i=b1i}
 const p=new Float64Array(N);for(let x=0;x<N;x++)p[x]=a0r[x]**2+a0i[x]**2+a1r[x]**2+a1i[x]**2;return p}
function cwalk(T){let p=new Float64Array(N);p[S]=1;for(let t=0;t<T;t++){const q=new Float64Array(N);for(let x=0;x<N;x++){q[(x+1)%N]+=p[x]/2;q[(x+N-1)%N]+=p[x]/2}p=q}return p}
function draw(){
 N=1<<NP;S=N/2;R.querySelectorAll('.tk').forEach(b=>b.classList.toggle('on',+b.dataset.n===NP));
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
  if(d%(N>32?8:N>8?4:1)===0)el('text',{x:bx+bw/2,y:Y0+H+16,'text-anchor':'middle',class:'m'},g).textContent=d;}
 el('text',{x:X0+W/2,y:Y0+H+36,'text-anchor':'middle',class:'m'},g).textContent='출발점에서의 거리 (파란 막대 = 양자, 회색 테두리 = 고전)';
 let L=0,Rr=0,sq=0,sc=0;for(let x=0;x<N;x++){const d=x-S;if(d<0&&d>-S)L+=q[x];if(d>0)Rr+=q[x];sq+=q[x]*d*d;sc+=c[x]*d*d}
 const pc=v=>(v*100).toFixed(1)+'%';
 ro.innerHTML='<div><span class="k">양자</span>왼쪽 '+pc(L)+' · 가운데 '+pc(q[S])+' · 오른쪽 '+pc(Rr)+' · 정반대 칸(±'+S+') '+pc(q[0])+'</div>'+
  '<div><span class="k">고전</span>가운데 '+pc(c[S])+'</div>'+
  '<div><span class="k">퍼짐 σ</span>양자 '+Math.sqrt(sq).toFixed(2)+' 칸 &nbsp; 고전 '+Math.sqrt(sc).toFixed(2)+' 칸'+(T>0?' &nbsp; (양자가 '+(Math.sqrt(sq)/Math.sqrt(sc)).toFixed(1)+'배)':'')+'</div>'+
  (T>S?'<div><span class="k">주의</span>'+N+'칸 원형 트랙이라 '+S+'걸음이 넘으면 양 끝이 반대편(출발점에서 ±'+S+'칸)에서 만나 다시 겹칩니다</div>':'');
}
draw();"""
    _show("e", "", body, script, {"STEPS0": str(steps), "PHASE0": str(phase), "ZERO0": "true" if coin == "zero" else "false", "NPOS0": str(n_pos)})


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


# ---------------------------------------------------------------- Part 4 그림
def show_spread_race(t=8, d=10):
    """퍼짐 σ 경주: 고전(√t)과 양자(약 0.54t)의 σ를 0 ~ 40걸음까지 그린다 (트랙 끝에 닿지 않는 긴 직선 위).

    t : 처음 고를 걸음 수 (1 ~ 10). '×4' 버튼은 t와 4t를 비교한다
    d : 목표 거리 (칸). 그 거리까지 퍼지는 데 필요한 걸음 수를 비교한다
    """
    t = int(t) if isinstance(t, (int, float)) and 1 <= t <= 10 else 8
    d = int(d) if isinstance(d, (int, float)) and 2 <= d <= 20 else 10
    body = r"""
<div class="bt">걸음 t <input class="ts" type="range" min="1" max="10" step="1" style="width:180px"> <b class="tv"></b>
 <button class="x4">×4 해 보기</button></div>
<div class="bt">목표 거리 d <input class="ds" type="range" min="2" max="20" step="1" style="width:180px"> <b class="dv"></b> 칸</div>
<svg width="100%" viewBox="0 0 680 300"><g class="g"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),ro=R.querySelector('.ro'),ts=R.querySelector('.ts'),ds=R.querySelector('.ds');
let t=T0,d=D0,X4=false;ts.value=t;ds.value=d;
ts.oninput=()=>{t=+ts.value;X4=false;draw()};ds.oninput=()=>{d=+ds.value;draw()};R.querySelector('.x4').onclick=()=>{X4=!X4;draw()};
const TM=40,N=128,S=64,r2=Math.SQRT2;
const sq=[0];(function(){let a0r=new Float64Array(N),a0i=new Float64Array(N),a1r=new Float64Array(N),a1i=new Float64Array(N);a0r[S]=1/r2;a1i[S]=1/r2;
 for(let k=1;k<=TM;k++){const b0r=new Float64Array(N),b0i=new Float64Array(N),b1r=new Float64Array(N),b1i=new Float64Array(N);
  for(let x=0;x<N;x++){const c0r=(a0r[x]+a1r[x])/r2,c0i=(a0i[x]+a1i[x])/r2,c1r=(a0r[x]-a1r[x])/r2,c1i=(a0i[x]-a1i[x])/r2;
   b0r[(x+N-1)%N]+=c0r;b0i[(x+N-1)%N]+=c0i;b1r[(x+1)%N]+=c1r;b1i[(x+1)%N]+=c1i}
  a0r=b0r;a0i=b0i;a1r=b1r;a1i=b1i;let v=0;for(let x=0;x<N;x++)v+=(a0r[x]**2+a0i[x]**2+a1r[x]**2+a1i[x]**2)*(x-S)**2;sq.push(Math.sqrt(v))}})();
const sc=k=>Math.sqrt(k);
const X0=60,W=580,Y0=20,H=220,YM=24,px=k=>X0+W*k/TM,py=v=>Y0+H-H*v/YM;
function draw(){
 R.querySelector('.tv').textContent=t;R.querySelector('.dv').textContent=d;R.querySelector('.x4').classList.toggle('on',X4);
 g.innerHTML='';
 for(let v=0;v<=YM;v+=4){el('line',{x1:X0,y1:py(v),x2:X0+W,y2:py(v),stroke:'#888','stroke-width':0.3},g);el('text',{x:X0-6,y:py(v),'text-anchor':'end','dominant-baseline':'central',class:'m'},g).textContent=v}
 for(let k=0;k<=TM;k+=10)el('text',{x:px(k),y:Y0+H+16,'text-anchor':'middle',class:'m'},g).textContent=k;
 el('text',{x:X0+W/2,y:Y0+H+34,'text-anchor':'middle',class:'m'},g).textContent='걸음 수 t';
 el('text',{x:14,y:Y0+H/2,class:'m',transform:'rotate(-90 14 '+(Y0+H/2)+')','text-anchor':'middle'},g).textContent='퍼짐 σ (칸)';
 // 목표 거리 선
 el('line',{x1:X0,y1:py(d),x2:X0+W,y2:py(d),stroke:'#D85A30','stroke-width':1,'stroke-dasharray':'5 4'},g);
 el('text',{x:X0+W-4,y:py(d)-6,'text-anchor':'end',class:'m'},g).textContent='목표 '+d+'칸';
 let pc='',pq='';for(let k=0;k<=TM;k++){pc+=(k?' ':'')+px(k)+','+py(sc(k));pq+=(k?' ':'')+px(k)+','+py(sq[k])}
 el('polyline',{points:pc,fill:'none',stroke:'#888','stroke-width':2.5},g);el('polyline',{points:pq,fill:'none',stroke:'#4C72B0','stroke-width':2.5},g);
 el('text',{x:px(TM)+4,y:py(sc(TM)),class:'m','dominant-baseline':'central'},g).textContent='고전';
 el('text',{x:px(TM)-4,y:py(sq[TM])-10,class:'m','text-anchor':'end'},g).textContent='양자';
 const mark=(k,lab)=>{el('line',{x1:px(k),y1:Y0,x2:px(k),y2:Y0+H,stroke:'#888','stroke-width':0.8,'stroke-dasharray':'2 3'},g);
  [[sc(k),'#888'],[sq[k],'#4C72B0']].forEach(([v,c])=>el('circle',{cx:px(k),cy:py(v),r:5,fill:c},g));
  el('text',{x:px(k),y:Y0-6,'text-anchor':'middle',class:'m'},g).textContent=lab};
 mark(t,'t = '+t);if(X4)mark(4*t,'4t = '+4*t);
 const kq=sq.findIndex(v=>v>=d),kc=d*d;
 if(kq>0)el('circle',{cx:px(kq),cy:py(d),r:6,fill:'none',stroke:'#4C72B0','stroke-width':2},g);
 if(kc<=TM)el('circle',{cx:px(kc),cy:py(d),r:6,fill:'none',stroke:'#888','stroke-width':2},g);
 const f=v=>v.toFixed(2);
 let h='<div><span class="k">t = '+t+'</span>고전 σ '+f(sc(t))+' · 양자 σ '+f(sq[t])+'</div>';
 if(X4)h+='<div><span class="k">4t = '+4*t+'</span>고전 σ '+f(sc(4*t))+' (<b>'+(sc(4*t)/sc(t)).toFixed(2)+'배</b>) · 양자 σ '+f(sq[4*t])+' (<b>'+(sq[4*t]/sq[t]).toFixed(2)+'배</b>)</div>';
 else h+='<div><span class="k">해 보기</span><b>×4 해 보기</b>를 누르면 걸음을 4배로 늘렸을 때 σ가 몇 배가 되는지 보입니다</div>';
 h+='<div><span class="k">'+d+'칸까지</span>고전 약 <b>'+kc+'걸음</b> (σ = √t) · 양자 약 <b>'+(kq>0?kq:'40 초과')+'걸음</b></div>';
 ro.innerHTML=h;
}
draw();"""
    _show("r", "", body, script, {"T0": str(t), "D0": str(d)})


def show_shots(steps=10, shots=200):
    """측정 횟수(shots) 실험: 정확한 분포에서 shots번 뽑아 막대를 그리고, shots별 오차가 1/√shots로 줄어드는 것을 보여 준다.

    steps : 걸음 수 (32칸, 16번 칸 출발, H+S 동전)
    shots : 처음 보여 줄 측정 횟수
    측정은 컴퓨터 난수로 흉내 낸 것이라 cudaq 없이 바로 돌아간다.
    """
    steps = int(steps) if isinstance(steps, (int, float)) and 1 <= steps <= 15 else 10
    body = r"""
<div class="bt">측정 횟수 <input class="ss" type="range" min="0" max="10" step="1" style="width:220px"> <b class="sv"></b>
 <button class="rr">🎲 다시 던지기</button><button class="eg">오차 그래프 그리기</button></div>
<svg width="100%" viewBox="0 0 680 250"><g class="g"></g></svg>
<svg width="100%" viewBox="0 0 680 230" class="s2" style="display:none"><g class="g2"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),g2=R.querySelector('.g2'),ro=R.querySelector('.ro'),ss=R.querySelector('.ss');
const SH=[10,20,50,100,200,500,1000,2000,5000,10000,20000];let k=Math.max(0,SH.indexOf(SHOTS0));if(SH.indexOf(SHOTS0)<0)k=4;ss.value=k;
const N=32,S=16,r2=Math.SQRT2,T=STEPS0;
const ex=(function(){let a0r=new Float64Array(N),a0i=new Float64Array(N),a1r=new Float64Array(N),a1i=new Float64Array(N);a0r[S]=1/r2;a1i[S]=1/r2;
 for(let t=0;t<T;t++){const b0r=new Float64Array(N),b0i=new Float64Array(N),b1r=new Float64Array(N),b1i=new Float64Array(N);
  for(let x=0;x<N;x++){const c0r=(a0r[x]+a1r[x])/r2,c0i=(a0i[x]+a1i[x])/r2,c1r=(a0r[x]-a1r[x])/r2,c1i=(a0i[x]-a1i[x])/r2;
   b0r[(x+N-1)%N]+=c0r;b0i[(x+N-1)%N]+=c0i;b1r[(x+1)%N]+=c1r;b1i[(x+1)%N]+=c1i}a0r=b0r;a0i=b0i;a1r=b1r;a1i=b1i}
 const p=new Float64Array(N);for(let x=0;x<N;x++)p[x]=a0r[x]**2+a0i[x]**2+a1r[x]**2+a1i[x]**2;return p})();
const cum=[];{let c=0;for(let x=0;x<N;x++){c+=ex[x];cum.push(c)}}
function sample(n){const h=new Float64Array(N);for(let i=0;i<n;i++){const u=Math.random();let x=0;while(x<N-1&&cum[x]<u)x++;h[x]++}for(let x=0;x<N;x++)h[x]/=n;return h}
function tv(h){let e=0;for(let x=0;x<N;x++)e+=Math.abs(h[x]-ex[x]);return e/2}
let est=sample(SH[k]);
ss.oninput=()=>{k=+ss.value;est=sample(SH[k]);draw()};R.querySelector('.rr').onclick=()=>{est=sample(SH[k]);draw()};
R.querySelector('.eg').onclick=()=>{errPlot()};
function draw(){
 R.querySelector('.sv').textContent=SH[k].toLocaleString()+'번';
 g.innerHTML='';const X0=50,W=600,Y0=15,H=180,bw=W/N;let mx=0;for(let x=0;x<N;x++)mx=Math.max(mx,ex[x],est[x]);mx=Math.ceil(mx*10)/10;
 for(let j=0;j<=4;j++){const y=Y0+H-H*j/4;el('line',{x1:X0,y1:y,x2:X0+W,y2:y,stroke:'#888','stroke-width':0.3},g);el('text',{x:X0-6,y:y,'text-anchor':'end','dominant-baseline':'central',class:'m'},g).textContent=Math.round(mx*j/4*100)+'%'}
 for(let x=0;x<N;x++){const bx=X0+x*bw;if(est[x]>0)el('rect',{x:bx+1,y:Y0+H-H*est[x]/mx,width:bw-2,height:H*est[x]/mx,fill:'#55A868'},g);
  if(ex[x]>1e-9)el('circle',{cx:bx+bw/2,cy:Y0+H-H*ex[x]/mx,r:3,fill:'var(--fg)'},g);
  if((x-S)%4===0)el('text',{x:bx+bw/2,y:Y0+H+16,'text-anchor':'middle',class:'m'},g).textContent=x-S}
 el('text',{x:X0+W/2,y:Y0+H+34,'text-anchor':'middle',class:'m'},g).textContent='출발점에서의 거리 (초록 막대 = 측정해서 센 값, 점 = 정확한 값)';
 ro.innerHTML='<div><span class="k">이번 오차</span><b>'+tv(est).toFixed(3)+'</b> (0 = 정확한 분포와 같음, 1 = 완전히 다름) &nbsp; '+T+'걸음, 32칸, H+S 동전</div>'+
  '<div><span class="k">해 보기</span>🎲를 여러 번 눌러 보세요. 측정 횟수가 적을수록 막대가 크게 흔들립니다</div>';
}
function errPlot(){
 R.querySelector('.s2').style.display='';g2.innerHTML='';const X0=60,W=560,Y0=15,H=170,REP=30;
 const lx=v=>X0+W*(Math.log10(v)-1)/(Math.log10(20000)-1),ly=v=>Y0+H*(Math.log10(0.5)-Math.log10(v))/(Math.log10(0.5)-Math.log10(0.002));
 [0.002,0.01,0.05,0.2].forEach(v=>{el('line',{x1:X0,y1:ly(v),x2:X0+W,y2:ly(v),stroke:'#888','stroke-width':0.3},g2);el('text',{x:X0-6,y:ly(v),'text-anchor':'end','dominant-baseline':'central',class:'m'},g2).textContent=v});
 [10,100,1000,10000].forEach(v=>el('text',{x:lx(v),y:Y0+H+16,'text-anchor':'middle',class:'m'},g2).textContent=v.toLocaleString());
 el('text',{x:X0+W/2,y:Y0+H+34,'text-anchor':'middle',class:'m'},g2).textContent='측정 횟수 (로그 눈금) · 점 = '+REP+'번 반복한 평균 오차 · 점선 = 1/√측정 횟수에 비례';
 const pts=SH.map(n=>{let e=0;for(let r=0;r<REP;r++)e+=tv(sample(n));return [n,e/REP]});
 const c=pts[4][1]*Math.sqrt(pts[4][0]);
 el('polyline',{points:SH.map(n=>lx(n)+','+ly(c/Math.sqrt(n))).join(' '),fill:'none',stroke:'#D85A30','stroke-width':1.5,'stroke-dasharray':'6 4'},g2);
 pts.forEach(([n,e])=>el('circle',{cx:lx(n),cy:ly(e),r:4.5,fill:'#55A868'},g2));
 const e100=pts[3][1],e1e4=pts[9][1];
 ro.innerHTML+='<div><span class="k">오차 그래프</span>100번 '+e100.toFixed(3)+' → 10,000번 '+e1e4.toFixed(3)+': 측정을 100배 늘리면 오차는 약 '+(e100/e1e4).toFixed(1)+'배 줄어듭니다 (√100 = 10)</div>';
}
draw();"""
    _show("s", "", body, script, {"STEPS0": str(steps), "SHOTS0": str(int(shots))})


# ---------------------------------------------------------------- Part 5 그림
def show_hypercube(steps=4, mode="spread", marked=10):
    """4차원 하이퍼큐브(꼭짓점 16개) 위의 양자 보행.

    mode   : "spread" = 0000에서 출발해 반대편 1111까지 퍼지기 (양자 대 고전 랜덤 워크)
             "search" = SKW 탐색. 표시한 꼭짓점 하나에서만 동전 대신 −1을 곱한다.
                        그림에서 꼭짓점을 눌러 표시를 옮길 수 있다
    steps  : 처음 보여 줄 걸음 수 (0 ~ 12)
    marked : 탐색 모드에서 표시할 꼭짓점 번호 (0 ~ 15)
    """
    steps = int(steps) if isinstance(steps, (int, float)) and 0 <= steps <= 12 else 4
    marked = int(marked) if isinstance(marked, (int, float)) and 0 <= marked <= 15 else 10
    body = r"""
<div class="bt">걸음 <input class="sl" type="range" min="0" max="12" step="1" style="width:240px"> <b class="sv"></b></div>
<div class="bt">모드: <button class="m1">퍼짐 (0000 → 1111)</button><button class="m2">탐색 (SKW)</button></div>
<svg width="100%" viewBox="0 0 680 330"><g class="g"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),ro=R.querySelector('.ro'),sl=R.querySelector('.sl');let T=STEPS_0,MODE=MODE_0,MK=MARK_0;sl.value=T;
sl.oninput=()=>{T=+sl.value;draw()};R.querySelector('.m1').onclick=()=>{MODE='spread';draw()};R.querySelector('.m2').onclick=()=>{MODE='search';draw()};
function spread(){const Q=[],C=[];let a=Array.from({length:16},()=>[0,0,0,0]);a[0]=[.5,.5,.5,.5];let p=new Array(16).fill(0);p[0]=1;
 for(let t=0;t<=12;t++){Q.push(a.map(r=>r.reduce((s,x)=>s+x*x,0)));C.push(p.slice());
  const b=Array.from({length:16},()=>[0,0,0,0]);
  for(let v=0;v<16;v++){const m=(a[v][0]+a[v][1]+a[v][2]+a[v][3])/2;for(let j=0;j<4;j++)b[v^(1<<j)][j]+=m-a[v][j]}
  a=b;const q=new Array(16).fill(0);for(let v=0;v<16;v++)for(let j=0;j<4;j++)q[v^(1<<j)]+=p[v]/4;p=q}return {Q,C}}
function search(mk){const Q=[];let a=Array.from({length:16},()=>[.125,.125,.125,.125]);
 for(let t=0;t<=12;t++){Q.push(a.map(r=>r.reduce((s,x)=>s+x*x,0)));const b=Array.from({length:16},()=>[0,0,0,0]);
  for(let v=0;v<16;v++){const m=(a[v][0]+a[v][1]+a[v][2]+a[v][3])/2;for(let j=0;j<4;j++)b[v^(1<<j)][j]+=(v===mk?-a[v][j]:m-a[v][j])}a=b}return Q}
const SP=spread();
function pos(v,cx,cy){const b=[v&1,(v>>1)&1,(v>>2)&1,(v>>3)&1],s=b[3]?0.42:1;
 return [cx+(b[0]?1:-1)*95*s+(b[2]?32:-32)*s,cy+(b[1]?1:-1)*85*s+(b[2]?-26:26)*s]}
const lab=v=>[(v>>3)&1,(v>>2)&1,(v>>1)&1,v&1].join('');
function cube(P,cx,cy,title,col,target,tag,click){
 el('text',{x:cx,y:22,'text-anchor':'middle'},g).textContent=title;
 for(let v=0;v<16;v++)for(let j=0;j<4;j++){const w=v^(1<<j);if(w>v){const [x1,y1]=pos(v,cx,cy),[x2,y2]=pos(w,cx,cy);el('line',{x1,y1,x2,y2,stroke:'#888','stroke-width':0.6,opacity:0.6},g)}}
 for(let v=0;v<16;v++){const [x,y]=pos(v,cx,cy),r=3+22*Math.sqrt(P[v]);const gg=el('g',{style:click?'cursor:pointer':''},g);
  el('circle',{cx:x,cy:y,r:Math.max(r,9),fill:'transparent'},gg);
  el('circle',{cx:x,cy:y,r:r,fill:col,opacity:P[v]>1e-9?0.85:0.15,stroke:v===target?'#D85A30':'none','stroke-width':3},gg);
  if(v===target||(tag&&v===0))el('text',{x:x+14,y:y-14,'text-anchor':'middle',class:'m'},gg).textContent=lab(v)+(v===target?' '+tag:' 출발');
  if(click)gg.onclick=()=>click(v)}}
const pc=v=>(v*100).toFixed(1)+'%';
function draw(){R.querySelector('.sv').textContent=T;g.innerHTML='';
 R.querySelector('.m1').classList.toggle('on',MODE==='spread');R.querySelector('.m2').classList.toggle('on',MODE==='search');
 if(MODE==='spread'){
  cube(SP.Q[T],170,175,'양자 보행 (그로버 동전)','#4C72B0',15,'목표');cube(SP.C[T],510,175,'고전 랜덤 워크','#888',15,'목표');
  ro.innerHTML='<div><span class="k">1111 도착</span>양자 <b>'+pc(SP.Q[T][15])+'</b> · 고전 <b>'+pc(SP.C[T][15])+'</b> &nbsp; (동그라미 크기 = 확률, 주황 테두리 = 목표 1111)</div>'+
   '<div><span class="k">읽는 법</span>바깥 정육면체 = 맨 앞자리 0, 안쪽 정육면체 = 맨 앞자리 1. 선은 한 자리만 다른 꼭짓점끼리. 0000에서 1111까지 최단 4걸음</div>'+
   (T===4?'<div><span class="k">4걸음</span>최단 경로 24개(4 × 3 × 2 × 1)의 화살표가 1111에서 같은 방향으로 만나 커집니다</div>':'');
  return}
 const Q=search(MK);
 cube(Q[T],170,175,'양자 탐색 (SKW) · 꼭짓점을 눌러 표시 옮기기','#4C72B0',MK,'표시',v=>{MK=v;draw()});
 // 오른쪽: 표시된 꼭짓점이 나올 확률, 걸음(= 검사기 사용 횟수)별
 const X0=380,W=270,Y0=40,H=220,px=k=>X0+W*k/12,py=v=>Y0+H-H*v/0.5;
 el('text',{x:X0+W/2,y:22,'text-anchor':'middle'},g).textContent='표시된 꼭짓점을 찾을 확률';
 [0,0.1,0.2,0.3,0.4,0.5].forEach(v=>{el('line',{x1:X0,y1:py(v),x2:X0+W,y2:py(v),stroke:'#888','stroke-width':0.3},g);el('text',{x:X0-6,y:py(v),'text-anchor':'end','dominant-baseline':'central',class:'m'},g).textContent=Math.round(v*100)+'%'});
 for(let k=0;k<=12;k+=2)el('text',{x:px(k),y:Y0+H+14,'text-anchor':'middle',class:'m'},g).textContent=k;
 el('text',{x:X0+W/2,y:Y0+H+30,'text-anchor':'middle',class:'m'},g).textContent='검사기를 부른 횟수 (= 걸음 수)';
 let lq='',lc='';for(let k=0;k<=12;k++){lq+=(k?' ':'')+px(k)+','+py(Q[k][MK]);lc+=(k?' ':'')+px(k)+','+py(Math.min(0.5,k/16))}
 el('polyline',{points:lc,fill:'none',stroke:'#888','stroke-width':2.5},g);el('polyline',{points:lq,fill:'none',stroke:'#4C72B0','stroke-width':2.5},g);
 el('line',{x1:px(T),y1:Y0,x2:px(T),y2:Y0+H,stroke:'#D85A30','stroke-width':1,'stroke-dasharray':'3 3'},g);
 ro.innerHTML='<div><span class="k">지금 '+T+'걸음</span>표시된 '+lab(MK)+'이 나올 확률: 양자 <b>'+pc(Q[T][MK])+'</b> · 고전(검사기로 꼭짓점 '+T+'개를 하나씩 확인) <b>'+pc(Math.min(1,T/16))+'</b> · 무작정 찍기 6.3%</div>'+
  (T>5?'<div><span class="k">주의</span>양자 탐색은 너무 오래 걸으면 확률이 다시 흩어집니다. 언제 멈춰 측정할지(약 √N 걸음)를 미리 알아야 합니다</div>':'')+
  '<div><span class="k">표시란?</span>실제로는 사람이 답을 찍는 게 아니라 <b>\'이 꼭짓점이 조건을 만족하나?\'를 검사하는 회로(오라클)</b>가 이 자리를 대신합니다. 검사기는 답이 어딘지 몰라도 됩니다</div>'+
  '<div><span class="k">정직하게</span>꼭짓점 16개에서는 차이가 작습니다. 꼭짓점이 N개면 고전은 검사기를 약 N번, 양자 탐색은 약 √N번 부르면 되므로, N이 클수록 차이가 벌어집니다</div>';
}
draw();"""
    _show("h", "", body, script, {"STEPS_0": str(steps), "MODE_0": "'search'" if mode == "search" else "'spread'", "MARK_0": str(marked)})


def show_network(t=2.5, start=0):
    """8노드 네트워크에서 고전 확산(e^{-Lt})과 연속 시간 양자 보행(e^{-iAt})을 비교한다.

    t     : 처음 보여 줄 시간 (0 ~ 6)
    start : 출발 노드 (0 ~ 7)
    그림에서 노드를 눌러 출발점을 바꾸고, '연결 편집'을 켜고 두 노드를 차례로 누르면 연결을 넣거나 뺀다.
    """
    t = float(t) if isinstance(t, (int, float)) and 0 <= t <= 6 else 2.5
    start = int(start) if isinstance(start, (int, float)) and 0 <= start <= 7 else 0
    body = r"""
<div class="bt">시간 t <input class="ts" type="range" min="0" max="24" step="1" style="width:220px"> <b class="tv"></b></div>
<div class="bt">연결: <button class="p0">원래 네트워크</button><button class="p1">다리 2개 (2–5 추가)</button><button class="p2">다리 끊기</button>
 <span style="width:8px"></span><button class="ed">연결 편집 끄기</button></div>
<svg width="100%" viewBox="0 0 680 420"><g class="g"></g></svg>
<div class="ro"></div>"""
    script = r"""
const g=R.querySelector('.g'),ro=R.querySelector('.ro'),ts=R.querySelector('.ts');
const BASE=[[0,1],[0,2],[1,2],[2,3],[3,4],[4,5],[4,6],[5,6],[6,7],[5,7]];
let E=BASE.map(e=>e.slice()),K=Math.round(TIME_0/0.25),ST=START_0,EDIT=false,SEL=-1;ts.value=K;
ts.oninput=()=>{K=+ts.value;draw()};
R.querySelector('.p0').onclick=()=>{E=BASE.map(e=>e.slice());draw()};
R.querySelector('.p1').onclick=()=>{E=BASE.map(e=>e.slice());E.push([2,5]);draw()};
R.querySelector('.p2').onclick=()=>{E=BASE.filter(e=>!(e[0]===3&&e[1]===4)).map(e=>e.slice());draw()};
R.querySelector('.ed').onclick=()=>{EDIT=!EDIT;SEL=-1;draw()};
function jacobi(M){const n=M.length,a=M.map(r=>r.slice()),V=M.map((r,i)=>r.map((_,j)=>i===j?1:0));
 for(let sw=0;sw<60;sw++){let off=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)off+=a[i][j]**2;if(off<1e-22)break;
  for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){if(Math.abs(a[p][q])<1e-15)continue;
   const th=(a[q][q]-a[p][p])/(2*a[p][q]),t=Math.sign(th||1)/(Math.abs(th)+Math.sqrt(th*th+1)),c=1/Math.sqrt(t*t+1),s=t*c;
   for(let k=0;k<n;k++){const akp=a[k][p],akq=a[k][q];a[k][p]=c*akp-s*akq;a[k][q]=s*akp+c*akq}
   for(let k=0;k<n;k++){const apk=a[p][k],aqk=a[q][k];a[p][k]=c*apk-s*aqk;a[q][k]=s*apk+c*aqk}
   for(let k=0;k<n;k++){const vkp=V[k][p],vkq=V[k][q];V[k][p]=c*vkp-s*vkq;V[k][q]=s*vkp+c*vkq}}}
 return {w:a.map((r,i)=>r[i]),V}}
function mats(){const A=Array.from({length:8},()=>new Array(8).fill(0));E.forEach(([i,j])=>{A[i][j]=1;A[j][i]=1});
 const L=A.map((r,i)=>r.map((x,j)=>i===j?r.reduce((s,y)=>s+y,0):-x));return {A,L,ea:jacobi(A),el:jacobi(L)}}
function qprob(ea,s,t){const {w,V}=ea,p=[];for(let i=0;i<8;i++){let re=0,im=0;for(let k=0;k<8;k++){const c=V[i][k]*V[s][k];re+=c*Math.cos(w[k]*t);im-=c*Math.sin(w[k]*t)}p.push(re*re+im*im)}return p}
function cprob(el_,s,t){const {w,V}=el_,p=[];for(let i=0;i<8;i++){let v=0;for(let k=0;k<8;k++)v+=V[i][k]*V[s][k]*Math.exp(-w[k]*t);p.push(Math.max(0,v))}return p}
const PX=[[-1.6,-0.9],[-1.6,0.9],[-0.85,0],[-0.3,0],[0.3,0],[0.85,-0.9],[0.85,0.9],[1.6,0]];
function draw(){
 const t=K*0.25;R.querySelector('.tv').textContent=t.toFixed(2);R.querySelector('.ed').textContent=EDIT?'연결 편집 끄기 (켜짐: 두 노드를 차례로 누르기)':'연결 편집 켜기';R.querySelector('.ed').classList.toggle('on',EDIT);
 const M=mats(),q=qprob(M.ea,ST,t),c=cprob(M.el,ST,t);g.innerHTML='';
 const panel=(P,cx,title,col)=>{el('text',{x:cx,y:18,'text-anchor':'middle'},g).textContent=title;
  el('line',{x1:cx,y1:30,x2:cx,y2:190,stroke:'#888','stroke-dasharray':'4 4','stroke-width':0.6},g);
  const xy=i=>[cx+PX[i][0]*90,110+PX[i][1]*55];
  E.forEach(([i,j])=>{const [x1,y1]=xy(i),[x2,y2]=xy(j);el('line',{x1,y1,x2,y2,stroke:'#888','stroke-width':1.2},g)});
  for(let i=0;i<8;i++){const [x,y]=xy(i);const gg=el('g',{style:'cursor:pointer'},g);
   el('circle',{cx:x,cy:y,r:16,fill:'none',stroke:i===SEL?'#D85A30':(i<4?'#DD8452':'#4C72B0'),'stroke-width':i===SEL?3:1.5},gg);
   el('circle',{cx:x,cy:y,r:2+14*Math.sqrt(P[i]),fill:col,opacity:0.85},gg);
   const tx=el('text',{x:x,y:y-24,'text-anchor':'middle',class:'m'},gg);tx.textContent=i+(i===ST?' 출발':'');
   gg.onclick=()=>{if(!EDIT){ST=i;draw();return}
    if(SEL<0){SEL=i;draw();return}if(SEL!==i){const a=Math.min(SEL,i),b=Math.max(SEL,i),k=E.findIndex(e=>e[0]===a&&e[1]===b);if(k>=0)E.splice(k,1);else E.push([a,b])}SEL=-1;draw()}}};
 panel(c,170,'고전 확산 (네트워크 전파)','#888');panel(q,510,'양자 보행 (CTQW)','#4C72B0');
 // 모듈 B 확률 시간 그래프
 const X0=70,W=560,Y0=222,H=120,KM=24,px=k=>X0+W*k/KM,py=v=>Y0+H-H*v;
 for(let v=0;v<=1;v+=0.25){el('line',{x1:X0,y1:py(v),x2:X0+W,y2:py(v),stroke:'#888','stroke-width':0.3},g);el('text',{x:X0-6,y:py(v),'text-anchor':'end','dominant-baseline':'central',class:'m'},g).textContent=Math.round(v*100)+'%'}
 for(let k=0;k<=KM;k+=4)el('text',{x:px(k),y:Y0+H+14,'text-anchor':'middle',class:'m'},g).textContent=(k*0.25).toFixed(0);
 el('text',{x:X0+W/2,y:Y0+H+30,'text-anchor':'middle',class:'m'},g).textContent='시간 t · 모듈 B(노드 4~7)에 있을 확률 (회색 = 고전, 파랑 = 양자)';
 let lq='',lc='';const qB=[],cB=[];for(let k=0;k<=KM;k++){const a=qprob(M.ea,ST,k*0.25),b=cprob(M.el,ST,k*0.25);qB.push(a[4]+a[5]+a[6]+a[7]);cB.push(b[4]+b[5]+b[6]+b[7]);lq+=(k?' ':'')+px(k)+','+py(qB[k]);lc+=(k?' ':'')+px(k)+','+py(cB[k])}
 el('polyline',{points:lc,fill:'none',stroke:'#888','stroke-width':2.5},g);el('polyline',{points:lq,fill:'none',stroke:'#4C72B0','stroke-width':2.5},g);
 el('line',{x1:px(K),y1:Y0,x2:px(K),y2:Y0+H,stroke:'#D85A30','stroke-width':1,'stroke-dasharray':'3 3'},g);
 // 한 걸음 번짐 (출발 노드에서)
 const deg=M.A[ST].reduce((s,x)=>s+x,0),nb=[];for(let j=0;j<8;j++)if(M.A[ST][j])nb.push(j);
 const s1=qprob(M.ea,ST,0.25),s2=qprob(M.ea,ST,1.0),pc=v=>(v*100).toFixed(1)+'%';
 const row=(name,P)=>'<tr><td>'+name+'</td><td>'+pc(P[ST])+'</td>'+nb.map(j=>'<td>'+pc(P[j])+'</td>').join('')+'<td>'+pc(1-P[ST]-nb.reduce((s,j)=>s+P[j],0))+'</td></tr>';
 const cl=new Array(8).fill(0);nb.forEach(j=>cl[j]=1/deg);
 ro.innerHTML='<div><span class="k">지금 t = '+t.toFixed(2)+'</span>모듈 B: 고전 '+pc(cB[K])+' · 양자 '+pc(qB[K])+' &nbsp; (노드를 누르면 출발점 변경)</div>'+
  '<div><span class="k">한 걸음 번짐</span>노드 '+ST+'(이웃 '+deg+'개)에서 한 걸음 갔을 때</div>'+
  '<table style="font-size:13px;border-collapse:collapse;margin:4px 0 4px 110px" cellpadding="4"><tr><th style="text-align:left">방식</th><th>제자리</th>'+nb.map(j=>'<th>이웃 '+j+'</th>').join('')+'<th>그 너머</th></tr>'+
  row('고전 랜덤 워크 (1/이웃 수)',cl)+row('양자 CTQW, DT = 0.25',s1)+row('양자 CTQW, DT = 1.0',s2)+'</table>';
}
draw();"""
    _show("n", "", body, script, {"TIME_0": str(t), "START_0": str(start)})
