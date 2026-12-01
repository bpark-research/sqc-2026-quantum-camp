"""강사 서버에서 Day 4 Part 1 벤치마크를 미리 재서 bench_ibs_a100.json으로 저장한다.

GPU가 없는 실습 환경(QuREKA 등)에서도 노트북 1-4 그래프에 이 결과가 점선으로 함께 표시됩니다.
사용법 (ibs-a100에서, cudaq-env를 켠 상태):
    cd day4-hybrid-ai && python bench_ref.py
"""
import warnings; warnings.filterwarnings("ignore")
import cudaq, json, platform, subprocess, time

CPU_SIZES = [8, 12, 16, 18, 20]
GPU_SIZES = [8, 12, 16, 18, 20, 22, 24, 26, 28, 30]


@cudaq.kernel
def bench(n: int, layers: int):          # 노트북 1-4와 같은 회로
    q = cudaq.qvector(n)
    for l in range(layers):
        for i in range(n):
            ry(0.3 * (i + 1), q[i])
        for i in range(n - 1):
            x.ctrl(q[i], q[i + 1])
    mz(q)


def time_it(target, sizes):
    cudaq.set_target(target)
    cudaq.sample(bench, 4, 1, shots_count=10)            # 준비 운동 (컴파일, GPU 초기화)
    out = []
    for n in sizes:
        t = time.time(); cudaq.sample(bench, n, 5, shots_count=1000)
        out.append(round(time.time() - t, 4))
        print(f"  [{target}] {n} qubits: {out[-1]:.3f} s", flush=True)
    return out


def gpu_name():
    try:
        return subprocess.run(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"],
                              capture_output=True, text=True).stdout.splitlines()[0].strip()
    except Exception:
        return "GPU"


ref = {"label": "강사 서버(ibs-a100)",
       "cpu": {"n": CPU_SIZES, "t": time_it("qpp-cpu", CPU_SIZES)}}
if cudaq.has_target("nvidia"):
    ref["gpu"] = {"n": GPU_SIZES, "t": time_it("nvidia", GPU_SIZES)}
ref["note"] = (f"점선은 강사 서버에서 미리 잰 값입니다: {gpu_name()}, "
               f"{platform.node()}, CUDA-Q {cudaq.__version__.split('(')[0].replace('CUDA-Q Version', '').strip()}, "
               f"{time.strftime('%Y-%m-%d')}")
json.dump(ref, open("bench_ibs_a100.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("저장: bench_ibs_a100.json")
