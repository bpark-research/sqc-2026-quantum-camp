"""Day 4 Part 3: 학습된 PQC를 실제 QPU(또는 에뮬레이터)에 '따로' 제출하는 작업 스크립트.

노트북이 이 파일을 별도 프로세스로 실행합니다(subprocess). 그래서 QPU가 일하는 동안
노트북은 다른 셀(3-7 반 전체 실험)을 계속 실행할 수 있습니다. 슈퍼컴퓨터의 작업 제출과 같은 방식입니다.

    python qpu_job.py <작업 파일.json>

작업 파일(spec)에는 backend, shots, layers, theta, 분자별 각도(f)가 들어 있습니다.
진행 상황과 결과는 spec의 "result" 경로에 JSON으로 계속 적습니다.
    status : "queued" → "running" → "done" (또는 "error")

backend 값
    "local"                   : 이 컴퓨터의 CPU 시뮬레이터 (QuREKA 밖에서 연습용, 대기 시간을 흉내 냄)
    "sdt.qubesim-mimiq"       : QuREKA 에뮬레이터
    "ionq.forte-enterprise-1" : 실제 IonQ QPU (비용 발생, 강사 안내에 따라)
"""
import json
import os
import sys
import time
import traceback


def build_kernel(cudaq, f, theta, layers):
    """노트북의 pqc와 같은 회로를, 인자 없는 커널로 만든다 (각도를 숫자로 박아 넣음).

    QuREKA 제출은 인자 없는 커널을 쓰므로(Day 3의 walk2_export와 같은 이유) kernel builder로 만든다.
    마지막에 4큐비트를 모두 측정한다. 측정 문자열은 q0 q1 q2 q3 순서.
    """
    k = cudaq.make_kernel()
    q = k.qalloc(4)
    for i in range(4):                       # 데이터 인코딩
        k.ry(float(f[i]), q[i])
    t = 0
    for _ in range(layers):
        for i in range(4):                   # 학습된 회전
            k.ry(float(theta[t]), q[i]); t += 1
            k.rz(float(theta[t]), q[i]); t += 1
        for i in range(4):                   # 얽힘 (고리)
            k.cx(q[i], q[(i + 1) % 4])
        for i in range(4):                   # 데이터 재입력
            k.ry(float(f[i]), q[i])
    k.mz(q)
    return k


def write(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fp:
        json.dump(obj, fp, ensure_ascii=False, indent=1)
    os.replace(tmp, path)                    # 쓰는 도중에 노트북이 읽어도 깨지지 않게


def main(spec_path):
    spec = json.load(open(spec_path, encoding="utf-8"))
    out = {"status": "queued", "backend": spec["backend"], "shots": spec["shots"],
           "n_mols": len(spec["mols"]), "done_mols": 0, "started": time.time(), "results": []}
    write(spec["result"], out)
    try:
        import warnings; warnings.filterwarnings("ignore")
        import cudaq
        if spec["backend"] == "local":
            cudaq.set_target("qpp-cpu")
        else:
            cudaq.set_target("qureka", backend=spec["backend"])   # api_key 생략 (QuREKA 노트북 안)
        out["status"] = "running"; write(spec["result"], out)
        if spec["backend"] == "local":
            time.sleep(float(spec.get("local_wait", 0)))          # 실제 QPU 대기열을 흉내 내는 기다림
        for m in spec["mols"]:
            k = build_kernel(cudaq, m["f"], spec["theta"], spec["layers"])
            t0 = time.time()
            r = cudaq.sample(k, shots_count=int(spec["shots"]))
            out["results"].append({"name": m["name"], "index": m["index"], "label": m["label"],
                                   "counts": {b: int(c) for b, c in r.items()}, "seconds": round(time.time() - t0, 1)})
            out["done_mols"] += 1; write(spec["result"], out)
        out["status"] = "done"
    except Exception as e:                    # 실패해도 노트북에서 이유를 볼 수 있게 남긴다
        out["status"] = "error"
        out["error"] = f"{type(e).__name__}: {e}"
        out["trace"] = traceback.format_exc()[-1500:]
    out["finished"] = time.time()
    write(spec["result"], out)


if __name__ == "__main__":
    main(sys.argv[1])
