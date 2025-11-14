import time
import random
import string
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress

from backtracking import MS_backtracking as backtracking
from memoization import MS_backtracking_memoized as memoization
from dynamic import dynamic
import csv


def generate_string(length, seed=None):
    if seed is not None:
        random.seed(seed)
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def time_algorithm(algorithm, a, b, runs=3):
    times = []
    for _ in range(runs):
        start = time.perf_counter()
        result = algorithm(a, b)
        end = time.perf_counter()
        times.append(end - start)
    return sum(times) / len(times), result

def find_m(x, y):
    m, b, _, _, _ = linregress(np.log(x), np.log(y))
    return m 

test_cases = [
    (3, 3),
    (5, 5),
    (8, 8),
    (10, 10),
    (12, 12),
]

print("=" * 80)
print("BENCHMARK RESULTS")
print("=" * 80)
print(f"{'n':<6} {'m':<6} {'Backtracking (s)':<20} {'Memoization (s)':<20} {'Dynamic (s)':<20}")
print("-" * 80)

results = []

for n, m in test_cases:
    seed = hash((n, m)) % (2**32)
    a = "a" * n
    b = "a" * m
    
    try:
        bt_time, bt_result = time_algorithm(backtracking, a, b)
    except Exception as e:
        bt_time, bt_result = None, None
        print(f"Backtracking failed for n={n}, m={m}: {e}")
    
    try:
        mem_time, mem_result = time_algorithm(memoization, a, b)
    except Exception as e:
        mem_time, mem_result = None, None
        print(f"Memoization failed for n={n}, m={m}: {e}")
    
    try:
        dp_time, dp_result = time_algorithm(dynamic, a, b)
    except Exception as e:
        dp_time, dp_result = None, None
        print(f"Dynamic failed for n={n}, m={m}: {e}")
    
    if bt_result and mem_result and dp_result:
        if len(bt_result) != len(mem_result) or len(mem_result) != len(dp_result):
            print(f"WARNING: Results don't match for n={n}, m={m}")
    
    bt_str = f"{bt_time:.6f}" if bt_time else "N/A"
    mem_str = f"{mem_time:.6f}" if mem_time else "N/A"
    dp_str = f"{dp_time:.6f}" if dp_time else "N/A"
    
    print(f"{n:<6} {m:<6} {bt_str:<20} {mem_str:<20} {dp_str:<20}")
    
    results.append({
        'n': n, 'm': m,
        'backtracking': bt_time,
        'memoization': mem_time,
        'dynamic': dp_time
    })

print("=" * 80)

valid_results = [r for r in results if r['backtracking'] and r['memoization'] and r['dynamic']]
if valid_results:
    sizes = [r['n'] * r['m'] for r in valid_results]
    bt_times = [r['backtracking'] for r in valid_results]
    mem_times = [r['memoization'] for r in valid_results]
    dp_times = [r['dynamic'] for r in valid_results]

    csv_path = 'benchmark_results.csv'
    with open(csv_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['n', 'm', 'size', 'backtracking', 'memoization', 'dynamic'])
        for r in valid_results:
            writer.writerow([r['n'], r['m'], r['n'] * r['m'], r['backtracking'], r['memoization'], r['dynamic']])
    print(f"CSV saved to '{csv_path}'")

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, bt_times, 'r-o', label=f'Backtracking', linewidth=2)
    plt.plot(sizes, mem_times, 'b-s', label=f'Memoization', linewidth=2)
    plt.plot(sizes, dp_times, 'g-^', label=f'Eager', linewidth=2)
    plt.xlabel('Input Size (n * m)')
    plt.ylabel('Time (seconds)')
    plt.title('Algorithm Performance Comparison')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.yscale('log')
    plt.xscale('log')
    plt.tight_layout()
    plt.savefig('benchmark_graph.png', dpi=150)
    print("\nGraph saved to 'benchmark_graph.png'")

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, mem_times, 'b-s', label=f'Memoization', linewidth=2)
    plt.plot(sizes, dp_times, 'g-^', label=f'Eager', linewidth=2)
    plt.xlabel('Input Size (n * m)')
    plt.ylabel('Time (seconds)')
    plt.title('Eager vs Memoization Performance Comparison')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.yscale('log')
    plt.xscale('log')
    plt.tight_layout()
    plt.savefig('benchmark_eager_vs_memo.png', dpi=150)
    print("\nGraph saved to 'benchmark_eager_vs_memo.png'")

    sizes = [r['n'] + r['m'] for r in valid_results]
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, bt_times, 'r-o', label=f'Backtracking', linewidth=2)
    plt.plot(sizes, mem_times, 'b-s', label=f'Memoization', linewidth=2)
    plt.plot(sizes, dp_times, 'g-^', label=f'Eager', linewidth=2)
    plt.xlabel('Input Size (n + m)')
    plt.ylabel('Time (seconds)')
    plt.title('Algorithm Performance Comparison')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.yscale('log')
    plt.tight_layout()
    plt.savefig('backtrack.png', dpi=150)
    print("\nGraph saved to 'backtrack.png'")
