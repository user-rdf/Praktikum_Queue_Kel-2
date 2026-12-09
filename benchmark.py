"""Benchmark eksploratif (bukan ukuran universal): list.pop(0) vs deque.popleft.

Gunakan median repeat, beberapa ukuran input; hindari klaim selisih absolut universal.
"""
from collections import deque
from statistics import median
from time import perf_counter_ns
import csv

SIZES = (300, 1000, 3000, 9000, 18000)
REPEAT = 5

def profile(n, factory, pop):
    durations=[]
    for _ in range(REPEAT):
        obj=factory(range(n))
        start=perf_counter_ns()
        for _ in range(n):
            pop(obj)
        durations.append((perf_counter_ns()-start)/1_000_000)
    return median(durations)

if __name__ == '__main__':
    rows=[]
    for n in SIZES:
        a=profile(n, list, lambda obj:obj.pop(0))
        b=profile(n, deque, lambda obj:obj.popleft())
        rows.append({'n':n,'list_pop0_ms':round(a,4),'deque_popleft_ms':round(b,4)})
        print(rows[-1])
    with open('benchmark_queue.csv','w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    print('CSV benchmark_queue.csv tersimpan; mesin/ukuran memengaruhi hasil.')
