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
