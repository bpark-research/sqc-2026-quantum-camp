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
