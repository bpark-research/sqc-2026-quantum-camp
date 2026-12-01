"""Day 4 강의용 시각화 도우미.

노트북에서 `from hai_viz import show_hybrid_loop` 처럼 불러 씁니다.
JupyterLab과 VS Code에서 동작하며, 추가 패키지가 필요 없습니다.

    show_hybrid_loop()          고전 ↔ QPU 하이브리드 루프를 한 단계씩 따라가기
    show_hpc_stack()            set_target에 따라 코드가 어디서 실행되는지 (Slurm, QRMI·QDMI)
    show_memory_ladder(30)      큐비트 수별 상태 벡터 메모리와 장비별 한계
    show_bench(...)             CPU·GPU 실행 시간 그래프와 "2큐비트마다 몇 배?" 정답
    load_bench_ref()            강사 서버(ibs-a100)에서 미리 잰 벤치마크 결과 불러오기
"""
from IPython.display import HTML, display
import json
import os
import uuid

_HERE = os.path.dirname(os.path.abspath(__file__))

_BASE_CSS = r"""
#WID{--fg:var(--jp-content-font-color1,var(--vscode-editor-foreground,#222));--mut:var(--jp-content-font-color2,var(--vscode-descriptionForeground,#777));
 font-family:var(--jp-ui-font-family,var(--vscode-font-family,sans-serif));color:var(--fg);max-width:680px}
#WID .bt{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:4px 0 8px;font-size:14px}
#WID .bt button{padding:4px 10px;border:1px solid #888;border-radius:6px;background:transparent;color:var(--fg);font-size:14px;cursor:pointer}
#WID .bt button.on{background:#D85A30;border-color:#D85A30;color:#fff}
#WID svg text{fill:var(--fg);font-size:14px}
#WID svg text.m{fill:var(--mut);font-size:12px}
#WID .rd{font-size:14px;line-height:1.8}
#WID .rd span.k{display:inline-block;min-width:150px;color:var(--mut)}
#WID code{font-size:13px;padding:1px 6px;border-radius:4px;background:rgba(127,127,127,.15)}
#WID .src{font-size:12px;color:var(--mut);margin-top:6px}
"""


def _show(prefix, css, body, script, subs=None):
    u = prefix + uuid.uuid4().hex[:8]
    html = "<style>" + _BASE_CSS + css + "</style>\n" + body + "\n<script>\n(function(){\n" + script + "\n})();\n</script>"
    for k, v in (subs or {}).items():
        html = html.replace(k, v)
    display(HTML(html.replace("WID", u)))


# ─────────────────────────────────────────────────────────────
# 1-1. 하이브리드 루프
# ─────────────────────────────────────────────────────────────
def show_hybrid_loop(n_data=200):
    """고전 컴퓨터와 QPU가 주고받는 한 바퀴(① → ② → ③)를 버튼으로 따라간다.

    n_data : 한 번 반복할 때 QPU로 보내는 데이터(분자) 수. 회로 실행 횟수 계산에 쓴다.
    오른쪽 아래 손실 곡선은 모양만 보여 주는 예시 값이다 (실제 학습은 Part 3).
    """
    css = r"""
#WID rect.bx{fill:rgba(127,127,127,.08);stroke:#888;stroke-width:1;transition:all .25s}
#WID rect.bx.on{fill:rgba(216,90,48,.12);stroke:#D85A30;stroke-width:2}
#WID .st{transition:opacity .25s}
#WID path.ar{fill:none;stroke:#888;stroke-width:1.5;transition:all .25s}
#WID path.ar.on{stroke:#D85A30;stroke-width:3}
#WID text.al.on{fill:#D85A30;font-weight:600}
"""
    body = r"""
<div id="WID">
 <div class="bt"><button class="nx">다음 단계 ▶</button><button class="ff">100번 반복 ▶▶</button><button class="rs">처음부터</button></div>
 <svg width="100%" viewBox="0 0 680 330">
  <defs><marker id="WID_a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#888"/></marker>
        <marker id="WID_b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D85A30"/></marker></defs>
  <rect class="bx b0" x="10" y="20" width="300" height="160" rx="10"/>
  <text x="160" y="44" text-anchor="middle" font-weight="600">고전 컴퓨터 (CPU · GPU)</text>
  <g class="st s0"><rect x="26" y="62" width="268" height="46" rx="6" fill="rgba(127,127,127,.12)"/>
   <text x="40" y="82">① 데이터 준비 · 매개변수 θ 정하기</text><text class="m" x="40" y="100">분자 특성 x, 지금의 θ</text></g>
  <g class="st s2"><rect x="26" y="118" width="268" height="46" rx="6" fill="rgba(127,127,127,.12)"/>
   <text x="40" y="138">③ 손실 계산 → θ 고치기 (최적화)</text><text class="m" x="40" y="156">결과가 정답과 얼마나 다른가</text></g>
  <rect class="bx b1" x="430" y="20" width="240" height="160" rx="10"/>
  <text x="550" y="44" text-anchor="middle" font-weight="600">QPU (양자 회로)</text>
  <g class="st s1"><rect x="446" y="62" width="208" height="102" rx="6" fill="rgba(127,127,127,.12)"/>
   <text x="460" y="86">② 회로 실행 · 측정</text><text class="m" x="460" y="108">θ와 x로 회전 각도 결정</text>
   <text class="m" x="460" y="128">측정해서 ⟨Z⟩ 계산</text><text class="m" x="460" y="148">(지금은 CPU·GPU가 대신 시뮬레이션)</text></g>
  <path class="ar a0" d="M312,80 L426,80" marker-end="url(#WID_a)"/>
  <text class="al l0" x="370" y="70" text-anchor="middle">θ, x 보내기</text>
  <path class="ar a1" d="M426,140 L312,140" marker-end="url(#WID_a)"/>
  <text class="al l1" x="370" y="162" text-anchor="middle">⟨Z⟩ 돌려받기</text>
  <text class="m" x="370" y="112" text-anchor="middle">② ↔ ③ 반복</text>
  <g transform="translate(10,200)">
   <text x="0" y="14" font-weight="600">지금까지</text>
   <text class="m" x="0" y="44">반복 횟수</text><text class="it" x="130" y="44">0</text>
   <text class="m" x="0" y="70">QPU 회로 실행</text><text class="cc" x="130" y="70">0</text>
   <text class="m" x="0" y="96">고전 ↔ QPU 통신</text><text class="cm" x="130" y="96">0</text>
   <text class="m" x="0" y="122">한 번에 보내는 분자 NDATA개 기준</text>
  </g>
  <g transform="translate(380,200)">
   <text x="0" y="14" font-weight="600">손실 (예시 곡선)</text>
   <line x1="0" y1="120" x2="280" y2="120" stroke="#888"/><line x1="0" y1="24" x2="0" y2="120" stroke="#888"/>
   <path class="lc" fill="none" stroke="#D85A30" stroke-width="2" d=""/>
   <text class="m" x="280" y="114" text-anchor="end">반복 →</text>
  </g>
 </svg>
 <div class="rd"></div>
</div>"""
    script = r"""
const R=document.getElementById('WID');const q=s=>R.querySelector(s);
const N=NDATA,MAXK=400;let s=-1,k=0,calls=0,comm=0,hist=[];
const msg=['① 고전 컴퓨터가 데이터 x와 지금의 매개변수 θ를 준비합니다.',
 '② θ와 x를 QPU로 보내 회로를 실행하고, 측정해서 ⟨Z⟩를 돌려받습니다. 분자 '+N+'개면 회로도 '+N+'번 실행합니다.',
 '③ 돌려받은 ⟨Z⟩로 손실을 계산하고 θ를 조금 고칩니다. 그리고 다시 ②로 갑니다.'];
function loss(i){return 0.33+0.36*Math.exp(-i/70)+0.02*Math.sin(i*1.7)*Math.exp(-i/200)}
function draw(){
 [0,1,2].forEach(i=>{q('.s'+i).style.opacity=(s===i||s<0)?1:0.35});
 q('.b0').classList.toggle('on',s===0||s===2);q('.b1').classList.toggle('on',s===1);
 [0,1].forEach(i=>{const on=s===1;q('.a'+i).classList.toggle('on',on);q('.l'+i).classList.toggle('on',on);
   q('.a'+i).setAttribute('marker-end',on?'url(#WID_b)':'url(#WID_a)')});
 q('.it').textContent=k.toLocaleString();q('.cc').textContent=calls.toLocaleString();q('.cm').textContent=comm.toLocaleString()+' 번 왕복';
 let d='';hist.forEach((v,i)=>{const x=i/MAXK*280,y=120-(v-0.25)/0.5*96;d+=(i?'L':'M')+x.toFixed(1)+','+y.toFixed(1)});q('.lc').setAttribute('d',d);
 q('.rd').innerHTML=s<0?'<b>다음 단계</b>를 눌러 한 바퀴를 따라가 보세요.':msg[s]+
  (k>=100?'<br>💡 Part 3에서 실제로 학습할 때는 이런 반복을 수백 번 합니다. 회로 실행 횟수가 금방 수만 번이 되죠. 그래서 <b>시뮬레이터가 빨라야</b> 합니다.':'');}
function step(){if(s<0){s=0}else if(s===0){s=1;calls+=N;comm+=1}else if(s===1){s=2;k+=1;hist.push(loss(k))}else{s=1;calls+=N;comm+=1}draw()}
q('.nx').onclick=step;
q('.ff').onclick=()=>{if(s<0)s=0;for(let i=0;i<100&&k<MAXK;i++){calls+=N;comm+=1;k+=1;hist.push(loss(k))}s=2;draw()};
q('.rs').onclick=()=>{s=-1;k=0;calls=0;comm=0;hist=[];draw()};
draw();
"""
    _show("h", css, body, script, {"NDATA": str(int(n_data))})


# ─────────────────────────────────────────────────────────────
# 1-2. 슈퍼컴퓨터 센터 안의 QPU
# ─────────────────────────────────────────────────────────────
def show_hpc_stack(target="qpp-cpu"):
    """set_target 값에 따라 같은 코드가 어떤 길로 실행되는지 보여 준다.

    target : "qpp-cpu", "nvidia", "qpu" 중 처음에 선택할 것
    """
    css = r"""
#WID rect.ly{fill:rgba(127,127,127,.08);stroke:#888;stroke-width:1;transition:all .25s}
#WID rect.ly.on{fill:rgba(216,90,48,.12);stroke:#D85A30;stroke-width:2}
#WID g.off{opacity:.3}
#WID path.wire{fill:none;stroke:#D85A30;stroke-width:3;stroke-dasharray:6 5}
#WID .chips{display:flex;flex-wrap:wrap;gap:8px;margin:2px 0 8px}
#WID .chip{border:1px solid #888;border-radius:8px;padding:4px 10px;font-size:13px}
#WID .chip b{font-size:16px;color:#D85A30;margin-right:4px}
"""
    body = r"""
<div id="WID">
 <div class="chips">
  <div class="chip"><b>약 7배</b>지난 5년 동안 슈퍼컴퓨터 센터의 QPU 도입 증가</div>
  <div class="chip"><b>약 30곳</b>QPU를 들여놓는 중인 센터</div>
  <div class="chip"><b>50대+</b>도입 중인 QPU</div>
 </div>
 <div class="bt">cudaq.set_target( <button data-t="qpp-cpu">"qpp-cpu"</button><button data-t="nvidia">"nvidia"</button><button data-t="qpu">QPU</button> )</div>
 <svg width="100%" viewBox="0 0 680 360">
  <g class="L0"><rect class="ly r0" x="100" y="10" width="480" height="44" rx="8"/>
   <text x="340" y="30" text-anchor="middle" font-weight="600">내 코드: CUDA-Q 커널 + 최적화</text>
   <text class="m" x="340" y="47" text-anchor="middle">pqc, observe, minimize … 오늘 쓰는 코드 그대로</text></g>
  <g class="L1"><rect class="ly r1" x="100" y="70" width="480" height="44" rx="8"/>
   <text class="tg" x="340" y="97" text-anchor="middle" font-weight="600"></text></g>
  <g class="L2"><rect class="ly r2" x="100" y="130" width="480" height="44" rx="8"/>
   <text x="340" y="150" text-anchor="middle" font-weight="600">작업 스케줄러 (Slurm)</text>
   <text class="m" x="340" y="167" text-anchor="middle">"GPU 1개 주세요", "QPU 1대 주세요" → 차례가 오면 배정</text></g>
  <g class="L3"><rect class="ly r3" x="420" y="190" width="160" height="44" rx="8"/>
   <text x="500" y="210" text-anchor="middle" font-weight="600">연결 규격</text>
   <text class="m" x="500" y="227" text-anchor="middle">QRMI · QDMI</text></g>
  <g class="N0"><rect class="ly n0" x="100" y="260" width="140" height="70" rx="8"/>
   <text x="170" y="290" text-anchor="middle" font-weight="600">CPU 노드</text><text class="m" x="170" y="310" text-anchor="middle">qpp-cpu 시뮬레이터</text></g>
  <g class="N1"><rect class="ly n1" x="260" y="260" width="140" height="70" rx="8"/>
   <text x="330" y="290" text-anchor="middle" font-weight="600">GPU 노드</text><text class="m" x="330" y="310" text-anchor="middle">nvidia 시뮬레이터</text></g>
  <g class="N2"><rect class="ly n2" x="420" y="260" width="160" height="70" rx="8"/>
   <text x="500" y="290" text-anchor="middle" font-weight="600">QPU</text><text class="m" x="500" y="310" text-anchor="middle">IQM, IonQ, IBM …</text></g>
  <text class="m" x="20" y="36">코드</text><text class="m" x="20" y="96">실행 위치</text><text class="m" x="20" y="156">배정</text><text class="m" x="20" y="300">자원</text>
  <path class="wire" d=""/>
 </svg>
 <div class="rd"></div>
 <div class="src">출처: NVIDIA 블로그 "NVIDIA Expands Slurm to Bring Quantum Computing Into Supercomputing" (SC26, 2026년 11월), NVIDIA 개발자 블로그 "Integrating QPUs into Supercomputing Centers Using Slurm HRES Plugins"</div>
</div>"""
    script = r"""
const R=document.getElementById('WID');const q=s=>R.querySelector(s);
const T={
 'qpp-cpu':{tg:'cudaq.set_target("qpp-cpu")',on:['r0','r1','r2','n0'],off:['L3','N1','N2'],x:170,
  rd:'<b>CPU 시뮬레이터</b>: 큐비트 상태를 CPU 메모리에 담아 계산합니다. 노트북에서도 되지만 큐비트가 늘면 금방 느려집니다 (1-4에서 확인).'},
 'nvidia':{tg:'cudaq.set_target("nvidia")',on:['r0','r1','r2','n1'],off:['L3','N0','N2'],x:330,
  rd:'<b>GPU 시뮬레이터</b>: 같은 계산을 GPU가 수천 개 코어로 나눠 합니다. 코드는 한 글자도 안 바뀌고 target만 바뀝니다. 슈퍼컴퓨터에서는 Slurm으로 GPU를 요청해서 씁니다.'},
 'qpu':{tg:'cudaq.set_target("iqm" / "ionq" …)',on:['r0','r1','r2','r3','n2'],off:['N0','N1'],x:500,
  rd:'<b>실제 QPU</b>: 회로가 진짜 큐비트에서 실행됩니다. QPU는 한 노드에 꽂히는 장치가 아니라 센터 전체가 함께 쓰는 장비라서, 지금까지는 센터마다 따로 연결 프로그램을 만들어야 했습니다.<br>'+
  '<b>2026년 11월 Slurm 26.11</b>부터는 QPU를 GPU처럼 <code>--resources=qpu:1</code>로 요청하고 배정받을 수 있습니다. QPU 회사가 QRMI·QDMI 규격으로 연결을 한 번 만들면 어느 센터에서나 다시 씁니다. IBM, IQM, Pasqal, Quantinuum, Alice &amp; Bob 등이 참여합니다.<br>'+
  '이번 캠프에서는 QuREKA 플랫폼을 거쳐 QPU에 제출합니다.'}};
const btn=[...R.querySelectorAll('.bt button')];
function set(t){const c=T[t];btn.forEach(b=>b.className=b.dataset.t===t?'on':'');
 q('.tg').textContent=c.tg;
 R.querySelectorAll('rect.ly').forEach(r=>r.classList.remove('on'));c.on.forEach(k=>q('.'+k).classList.add('on'));
 ['L3','N0','N1','N2'].forEach(k=>q('.'+k).classList.toggle('off',c.off.includes(k)));
 const y3=t==='qpu'?'L340,176 L500,190 M500,234 L500,258':'L340,176 L'+c.x+',258';
 q('.wire').setAttribute('d','M340,54 L340,70 M340,114 L340,130 M340,174 '+y3);
 q('.rd').innerHTML=c.rd;}
btn.forEach(b=>b.onclick=()=>set(b.dataset.t));
set(T['TG0']?'TG0':'qpp-cpu');
"""
    _show("p", css, body, script, {"TG0": str(target)})


# ─────────────────────────────────────────────────────────────
# 1-3. 큐비트 수와 메모리
# ─────────────────────────────────────────────────────────────
def show_memory_ladder(n=30):
    """큐비트 수(슬라이더)에 따라 상태 벡터 메모리와 장비별로 담을 수 있는지를 보여 준다.

    n : 처음 보여 줄 큐비트 수 (1 ~ 50)
    """
    try:
        n = int(n)
    except (TypeError, ValueError):
        n = 30
    n = min(max(n, 1), 50)
    css = r"""
#WID input[type=range]{width:260px}
#WID .big{font-size:22px;font-weight:600;color:#D85A30}
#WID table{border-collapse:collapse;font-size:14px;margin-top:6px}
#WID td{padding:3px 12px 3px 0}
#WID td.ok{color:#1D9E75;font-weight:600} #WID td.no{color:#D85A30;font-weight:600}
"""
    body = r"""
<div id="WID">
 <div class="bt"><button class="mn">− 1</button><input type="range" min="1" max="50" value="N0"><button class="pl">+ 1</button>
  <span style="margin-left:8px">큐비트 <b class="nv"></b>개</span></div>
 <div class="bt"><button class="p16">complex128 · 16바이트 (CPU 기본)</button><button class="p8">complex64 · 8바이트 (GPU nvidia 기본)</button></div>
 <div class="rd"><span class="k">상태 수 2<sup>n</sup></span><span class="ns"></span><br><span class="k">필요한 메모리</span><span class="big mem"></span> <span class="m dbl" style="color:var(--mut)"></span></div>
 <svg width="100%" viewBox="0 0 680 185"><g class="ax"></g><rect class="bar" x="20" y="92" height="26" rx="4" fill="#D85A30" opacity=".85"/><g class="mk"></g></svg>
 <table class="tb"></table>
</div>"""
    script = r"""
const R=document.getElementById('WID');const q=s=>R.querySelector(s);const NS='http://www.w3.org/2000/svg';
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e}
const sl=q('input');let B=16;
const M=[['노트북 (메모리 16 GB)',16e9,'노트북'],['A100 GPU 한 장 (80 GB)',80e9,'A100'],['ibs-a100 서버 (메모리 566 GB)',566e9,'ibs-a100'],
 ['한강 GPU 노드 5개 (GH200 20장, GPU 메모리 1.92 TB)',20*96e9,'한강 5노드'],['한강 GPU 전체 (GH200 8,336장, GPU 메모리 800 TB)',8336*96e9,'한강 전체']];
const U=['B','KB','MB','GB','TB','PB','EB'];
function human(b){let i=0;while(b>=1000&&i<U.length-1){b/=1000;i++}return (b<10?b.toFixed(2):b<100?b.toFixed(1):Math.round(b).toLocaleString())+' '+U[i]}
const x0=20,x1=660,lo=1,hi=20; /* log10 10B .. 1e20B */
function X(b){return x0+(Math.log10(b)-lo)/(hi-lo)*(x1-x0)}
const ax=q('.ax');el('line',{x1:x0,y1:132,x2:x1,y2:132,stroke:'#888'},ax);
[[1e3,'1 KB'],[1e6,'1 MB'],[1e9,'1 GB'],[1e12,'1 TB'],[1e15,'1 PB'],[1e18,'1 EB']].forEach(([b,t])=>{
 el('line',{x1:X(b),y1:128,x2:X(b),y2:136,stroke:'#888'},ax);const e=el('text',{x:X(b),y:152,'text-anchor':'middle',class:'m'},ax);e.textContent=t});
const mk=q('.mk');M.forEach(([t,b,s],i)=>{el('line',{x1:X(b),y1:[66,48,30,48,30][i]+4,x2:X(b),y2:124,stroke:'#1D9E75','stroke-width':2,'stroke-dasharray':'4 3'},mk);
 const e=el('text',{x:X(b)+[-4,-4,-4,4,4][i],y:[66,48,30,48,30][i],'text-anchor':['end','end','end','start','start'][i],class:'m'},mk);e.textContent=s});
const lab=el('text',{x:0,y:176,'text-anchor':'middle',class:'m'},q('svg'));
function maxQ(b){return Math.floor(Math.log2(b/B))}
function draw(){const n=+sl.value,b=Math.pow(2,n)*B;
 q('.nv').textContent=n;q('.ns').textContent=(2n**BigInt(n)).toLocaleString()+' 개의 복소수';
 q('.mem').textContent=human(b);q('.dbl').textContent=n>1?'(큐비트 '+(n-1)+'개일 때의 2배)':'';
 q('.bar').setAttribute('width',Math.max(2,X(b)-x0));lab.setAttribute('x',Math.min(X(b),640));lab.textContent='큐비트 '+n+'개';
 q('.p16').classList.toggle('on',B===16);q('.p8').classList.toggle('on',B===8);
 q('.tb').innerHTML=M.map(([t,c])=>{const ok=b<=c;return '<tr><td>'+t+'</td><td class="'+(ok?'ok':'no')+'">'+(ok?'✓ 들어감':'✗ 넘침')+
  '</td><td style="color:var(--mut)">최대 '+maxQ(c)+'큐비트</td></tr>'}).join('')+
  '<tr><td colspan="3" style="color:var(--mut);padding-top:6px">※ 상태 벡터만 센 이론값입니다. 실제로는 계산용 여유 메모리가 더 필요합니다.<br>※ 한강은 GPU 메모리(GH200 한 장당 HBM3 96 GB, 노드당 4장 384 GB, GPU 파티션 2,084노드 8,336장)만 셌고, 상태 벡터를 여러 GPU에 나눠 담는 분산 시뮬레이션(<code>set_target("nvidia", option="mgpu")</code>)을 가정했습니다. 노드의 CPU 메모리(LPDDR5X 480 GB)까지 더해도 1큐비트 정도만 늘어납니다. 출처: KISTI 한강 시스템 개요.</td></tr>';}
sl.oninput=draw;q('.mn').onclick=()=>{sl.value=+sl.value-1;draw()};q('.pl').onclick=()=>{sl.value=+sl.value+1;draw()};
q('.p16').onclick=()=>{B=16;draw()};q('.p8').onclick=()=>{B=8;draw()};
draw();
"""
    _show("m", css, body, script, {"N0": str(n)})


# ─────────────────────────────────────────────────────────────
# 1-4. CPU · GPU 실행 시간
# ─────────────────────────────────────────────────────────────
def load_bench_ref(path=None):
    """강사 서버에서 bench_ref.py로 미리 잰 결과(bench_ibs_a100.json)를 불러온다. 없으면 None."""
    path = path or os.path.join(_HERE, "bench_ibs_a100.json")
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def show_bench(cpu_sizes, t_cpu, gpu_sizes=None, t_gpu=None, ref=None):
    """실행 시간을 로그 그래프로 그리고, 버튼을 누르면 "2큐비트마다 몇 배?"를 표시한다.

    cpu_sizes, t_cpu : 내 환경에서 잰 CPU 큐비트 수와 시간(초)
    gpu_sizes, t_gpu : 내 환경에서 잰 GPU 결과 (GPU가 없으면 None)
    ref              : load_bench_ref()로 불러온 강사 서버 결과 (점선으로 표시, 없으면 None)
    """
    series = [{"name": "내 CPU (qpp-cpu)", "n": list(cpu_sizes), "t": [float(v) for v in t_cpu], "c": "#378ADD", "dash": "", "grp": "내 환경", "kind": "cpu"}]
    if gpu_sizes and t_gpu:
        series.append({"name": "내 GPU (nvidia)", "n": list(gpu_sizes), "t": [float(v) for v in t_gpu], "c": "#1D9E75", "dash": "", "grp": "내 환경", "kind": "gpu"})
    if ref:
        lab = ref.get("label", "강사 서버")
        if ref.get("cpu"):
            series.append({"name": lab + " CPU", "n": ref["cpu"]["n"], "t": ref["cpu"]["t"], "c": "#378ADD", "dash": "5 4", "grp": lab, "kind": "cpu"})
        if ref.get("gpu"):
            series.append({"name": lab + " GPU", "n": ref["gpu"]["n"], "t": ref["gpu"]["t"], "c": "#1D9E75", "dash": "5 4", "grp": lab, "kind": "gpu"})
    note = ref.get("note", "") if ref else ""
    css = r"""
#WID .lg{display:flex;flex-wrap:wrap;gap:14px;font-size:13px;margin:2px 0 4px}
#WID .lg span{display:inline-flex;align-items:center;gap:6px}
"""
    body = r"""
<div id="WID">
 <div class="bt"><button class="rt">🤔 정답 보기: 2큐비트 늘 때마다 몇 배?</button><button class="ov">준비 시간 구역 보기</button></div>
 <div class="lg"></div>
 <svg width="100%" viewBox="0 0 680 340"><g class="gz"></g><g class="gr"></g><g class="ln"></g><g class="rl"></g></svg>
 <div class="rd"></div>
</div>"""
    script = r"""
const R=document.getElementById('WID');const q=s=>R.querySelector(s);const NS='http://www.w3.org/2000/svg';
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e}
const S=SERIES,NOTE=NOTETXT;
const all=S.flatMap(s=>s.t.filter(v=>v>0)),ns=S.flatMap(s=>s.n);
const nmin=Math.min(...ns)-1,nmax=Math.max(...ns)+1;
let ylo=Math.floor(Math.log10(Math.min(...all,0.01))),yhi=Math.ceil(Math.log10(Math.max(...all,1)));
const L=70,Rr=660,T=20,Bt=290;
const X=n=>L+(n-nmin)/(nmax-nmin)*(Rr-L),Y=t=>Bt-(Math.log10(Math.max(t,1e-6))-ylo)/(yhi-ylo)*(Bt-T);
const gr=q('.gr');
for(let e=ylo;e<=yhi;e++){el('line',{x1:L,y1:Y(10**e),x2:Rr,y2:Y(10**e),stroke:'rgba(127,127,127,.25)'},gr);
 const tx=el('text',{x:L-8,y:Y(10**e)+4,'text-anchor':'end',class:'m'},gr);tx.textContent=e>=0?(10**e)+' s':(10**e).toFixed(-e)+' s'}
for(let n=Math.ceil(nmin);n<=nmax;n++){if(n%2)continue;const tx=el('text',{x:X(n),y:Bt+18,'text-anchor':'middle',class:'m'},gr);tx.textContent=n}
const xl=el('text',{x:(L+Rr)/2,y:Bt+38,'text-anchor':'middle',class:'m'},gr);xl.textContent='큐비트 수';
const gz=q('.gz');const zr=el('rect',{x:L,y:Y(0.1),width:Rr-L,height:Bt-Y(0.1),fill:'rgba(239,159,39,.15)'},gz);
const zt=el('text',{x:Rr-6,y:Bt-8,'text-anchor':'end',class:'m'},gz);zt.textContent='0.1초 아래: 계산보다 준비(컴파일·호출) 시간이 큰 구역';gz.style.display='none';
const ln=q('.ln'),rl=q('.rl');rl.style.display='none';
S.forEach((s,si)=>{let d='';s.n.forEach((n,i)=>{d+=(i?'L':'M')+X(n)+','+Y(s.t[i])});
 el('path',{d:d,fill:'none',stroke:s.c,'stroke-width':2.5,'stroke-dasharray':s.dash},ln);
 s.n.forEach((n,i)=>{const c=el('circle',{cx:X(n),cy:Y(s.t[i]),r:4.5,fill:s.dash?'none':s.c,stroke:s.c,'stroke-width':2},ln);
  const ti=el('title',{},c);ti.textContent=s.name+': '+n+'큐비트, '+s.t[i].toFixed(3)+' s'});
 for(let i=1;i<s.n.length;i++){const dn=s.n[i]-s.n[i-1];if(dn<=0)continue;
  const f=Math.pow(s.t[i]/s.t[i-1],2/dn);const tx=el('text',{x:(X(s.n[i])+X(s.n[i-1]))/2,y:(Y(s.t[i])+Y(s.t[i-1]))/2+(s.dash?18:-8),'text-anchor':'middle'},rl);
  tx.textContent='×'+(f>=10?f.toFixed(0):f.toFixed(1));tx.style.fill=s.c;tx.style.fontSize='13px';tx.style.fontWeight='600'}});
q('.lg').innerHTML=S.map(s=>'<span><svg width="26" height="10"><line x1="0" y1="5" x2="26" y2="5" stroke="'+s.c+'" stroke-width="2.5" stroke-dasharray="'+s.dash+'"/></svg>'+s.name+'</span>').join('');
function cross(){const out=[];[...new Set(S.map(s=>s.grp))].forEach(g=>{
 const c=S.find(s=>s.grp===g&&s.kind==='cpu'),u=S.find(s=>s.grp===g&&s.kind==='gpu');if(!c||!u)return;
 const tc=n=>c.t[c.n.indexOf(n)],tu=n=>u.t[u.n.indexOf(n)],com=c.n.filter(n=>u.n.includes(n));if(!com.length)return;
 const first=com.find(n=>tu(n)<tc(n)),last=com[com.length-1],sp=tc(last)/tu(last);
 const umin=Math.min(...u.t),flat=u.n.filter((n,i)=>u.t[i]<3*umin).pop();
 out.push('<b>'+g+'</b>: '+(first!==undefined?'GPU가 CPU를 처음 앞지른 건 <b>'+first+'큐비트</b>':'잰 범위에서는 GPU가 CPU를 앞지르지 못했습니다')+
  ', '+last+'큐비트에서는 GPU가 약 <b>'+(sp>=10?Math.round(sp).toLocaleString():sp.toFixed(1))+'배</b> 빠릅니다. GPU 시간은 '+flat+'큐비트까지 거의 그대로입니다(준비 시간 구역).')});
 return out.length?out.join('<br>')+'<br>':''}
const base='점 위에 마우스를 올리면 시간이 보입니다.'+(NOTE?'<br>'+NOTE:'');
q('.rd').innerHTML=base;
q('.rt').onclick=()=>{const on=rl.style.display==='none';rl.style.display=on?'':'none';q('.rt').classList.toggle('on',on);
 q('.rd').innerHTML=on?'숫자는 <b>큐비트 2개당</b> 몇 배가 되는지입니다. 이론으로는 상태 수가 2×2 = <b>4배</b>이고, 큐비트가 늘면 게이트 수도 늘어 그보다 조금 더 커집니다.<br>'+
  cross()+'배수가 4보다 훨씬 작은 구간(주로 GPU의 작은 회로)은 계산이 아니라 <b>준비 시간</b>이 대부분인 구간입니다. GPU는 일을 나눠 맡기는 준비 비용이 있어서, 작은 회로에서는 CPU보다 느릴 수도 있습니다.<br>'+base:base};
q('.ov').onclick=()=>{const on=gz.style.display==='none';gz.style.display=on?'':'none';q('.ov').classList.toggle('on',on)};
"""
    _show("b", css, body, script, {"SERIES": json.dumps(series, ensure_ascii=False), "NOTETXT": json.dumps(note, ensure_ascii=False)})
