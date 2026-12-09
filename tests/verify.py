from pathlib import Path
import random
import subprocess
import sys
import time
import json

REPO = Path.cwd()
KIT = REPO.parent / (REPO.parent.name + '-kit')
INPUT = Path('/input')
OUTPUT = Path('/output')
rng = random.Random(20261209)
results = {}

def run(name, cases=None, content=None, expected=None, cap=1.6):
    assert not list(INPUT.iterdir()), 'input directory must be isolated'
    if content is None:
        lines = [str(len(cases))]
        for items, w in cases:
            lines.append(f'{len(items)} {w}')
            lines.extend(f'{a} {b}' for a, b in items)
        content = ('\n'.join(lines) + '\n').encode()
    src = INPUT / (name + '.in')
    dst = OUTPUT / (name + '.out')
    src.write_bytes(content)
    if dst.exists():
        dst.unlink()
    start = time.perf_counter()
    proc = subprocess.run([sys.executable, str(REPO / 'main.py')], stdin=subprocess.DEVNULL, capture_output=True, timeout=cap)
    elapsed = time.perf_counter() - start
    assert proc.returncode == 0, proc.stderr
    assert not proc.stdout, proc.stdout
    actual = list(map(int, dst.read_bytes().split()))
    if expected is not None:
        assert actual == expected, (name, actual, expected)
    if cases is not None:
        assert len(actual) == len(cases)
    src.unlink()
    dst.unlink()
    results[name] = round(elapsed, 6)
    print(f'{name}: PASS {elapsed:.6f}s', flush=True)
    return actual

def public():
    for name in ['ex1-brief', 'ex2-brief', 'ex3-edges', 'p1-practice']:
        expected = list(map(int, (KIT / 'examples/reference' / (name + '.out')).read_bytes().split()))
        run(name, content=(KIT / 'examples/input' / (name + '.in')).read_bytes(), expected=expected,
            cap=1.6 if name == 'p1-practice' else 1.0)

def frontier_reference(items, capacity):
    # Independent full-item Pareto recurrence (no half enumeration/search).
    frontier = {0: 0}
    for weight, value in items:
        updated = dict(frontier)
        for used, score in frontier.items():
            new_weight = used + weight
            if new_weight <= capacity:
                updated[new_weight] = max(updated.get(new_weight, -1), score + value)
        frontier = {}
        best = -1
        for used, score in sorted(updated.items()):
            if score > best:
                frontier[used] = score
                best = score
    return max(frontier.values())

def reference(items, w):
    usable = [(a,b) for a,b in items if a <= w and b]
    if len(usable) <= 20:
        def brute(i, room):
            if i == len(usable):
                return 0
            a,b = usable[i]
            best = brute(i + 1, room)
            if a <= room:
                best = max(best, b + brute(i + 1, room-a))
            return best
        return brute(0,w)
    # Independent textbook two-row recurrences on the smaller numeric axis.
    if w <= sum(b for a,b in usable):
        dp = [0] * (w+1)
        for a,b in usable:
            prev = dp
            dp = [prev[c] if c<a else max(prev[c],prev[c-a]+b) for c in range(w+1)]
        return dp[w]
    total = sum(b for a,b in usable)
    dp = [float('inf')] * (total+1)
    dp[0] = 0
    for a,b in usable:
        prev = dp
        dp = [prev[v] if v<b else min(prev[v],prev[v-b]+a) for v in range(total+1)]
    return max(v for v in range(total+1) if dp[v] <= w)

public()
if '--public' not in sys.argv:
    cases = [([],0),([],10), ([(3,9)],0), ([(5,9)],4), ([(5,9)],5),
             ([(1,0)]*40,100), ([(3,5)]*8,12), ([(3,5),(4,6)],7),
             ([(2,3),(3,4)],4), ([(10**12,10**9)]*20,10**18)]
    for _ in range(180):
        n = rng.randint(0,16)
        cases.append(([(rng.randint(1,50),rng.randint(0,100)) for _ in range(n)], rng.randint(0,100)))
    for _ in range(50):
        n = rng.randint(21,90)
        cases.append(([(rng.randint(1,90),rng.randint(0,10**6)) for _ in range(n)], rng.randint(20,180)))
    for _ in range(50):
        n = rng.randint(31,100)
        items = [(rng.randint(10**8,10**12),rng.randint(0,4)) for _ in range(n)]
        cases.append((items, sum(a for a,b in items)*rng.randint(2,7)//10))
    for _ in range(35):
        n = rng.randint(10,19)
        items = [(rng.randint(10**10,10**12),rng.randint(10**7,10**9)) for _ in range(n)]
        cases.append((items,sum(a for a,b in items)//2))
    for _ in range(30):
        items = [(rng.randint(1,100),rng.randint(0,5)) for _ in range(rng.randint(21,100))]
        cases.append((items,sum(a for a,b in items)))
    expected = [reference(items,w) for items,w in cases]
    run('correctness-355', cases, expected=expected)
    items = [(rng.randint(1,4000),rng.randint(1,10**9)) for _ in range(250)]
    items += [(rng.randint(4001,10**12),rng.randint(0,10**9)) for _ in range(19750)]
    run('N20000-W4000-250usable',[(items,4000)])
    run('N20000-W60',[([(rng.randint(1,60),rng.randint(0,10**9)) for _ in range(20000)],60)])
    fit = [(rng.randint(1,10**12),rng.randint(0,10**9)) for _ in range(15000)]
    fit_small = [(rng.randint(1,10**6),rng.randint(0,10**9)) for _ in range(10000)]
    heavy = [(rng.randint(9*10**11+1,10**12),rng.randint(0,10**9)) for _ in range(5000)]
    fitting = [(fit,sum(a for a,b in fit)),(fit,10**18),(fit_small+heavy,9*10**11)]
    run('3xN15000-allfit',fitting,expected=[sum(b for a,b in fit)]*2+[sum(b for a,b in fit_small)])
    mitms = []
    mitm_answers = []
    for n in (26,28,30):
        items = [(rng.randint(10**11,10**12),rng.randint(10**8,10**9)) for _ in range(n)]
        mitms.append((items,sum(a for a,b in items)//2))
        mitm_answers.append(frontier_reference(*mitms[-1]))
        run(f'MITM-N{n}',[mitms[-1]],expected=[mitm_answers[-1]])
    run('MITM-26-28-30-batch',mitms,expected=mitm_answers)
    items = [(a,a+800+rng.randint(-5,5)) for a in [rng.randint(1,4000) for _ in range(150)]]
    run('N150-W8000',[(items,8000)])
    small_values = []
    for _ in range(2):
        items = [(rng.randint(10**9,10**12),rng.randint(1,4)) for _ in range(500)]
        small_values.append((items,sum(a for a,b in items)*3//10))
    run('2xN500-values1-4',small_values,expected=[reference(a,b) for a,b in small_values])
    medium = []
    for _ in range(20):
        w = rng.randint(500,800)
        medium.append(([(rng.randint(1,w//2),rng.randint(0,10**6)) for _ in range(rng.randint(80,120))],w))
    run('20xN80-120-W500-800',medium,expected=[reference(a,b) for a,b in medium])
    tiny = [([(rng.randint(1,40),rng.randint(0,100)) for _ in range(rng.randint(1,12))],rng.randint(0,60)) for _ in range(1500)]
    run('1500-small-cases',tiny,expected=[reference(a,b) for a,b in tiny])
Path('/tmp/knapsack-results.json').write_text(json.dumps(results,indent=2)+'\n')
