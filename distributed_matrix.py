import argparse
import os
import random
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter


def check_dimensions(a, b):
    """Check that both matrices are rectangular and compatible."""
    if not a or not b or not a[0] or not b[0]:
        raise ValueError("Matrices cannot be empty.")
    if any(len(row) != len(a[0]) for row in a):
        raise ValueError("Matrix A must be rectangular.")
    if any(len(row) != len(b[0]) for row in b):
        raise ValueError("Matrix B must be rectangular.")
    if len(a[0]) != len(b):
        raise ValueError("Columns of A must equal rows of B.")


def serial_product(a, b):
    """Reference implementation: calculate each output element directly."""
    check_dimensions(a, b)
    return [
        [sum(row[k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for row in a
    ]


def calculate_block(job):
    """A worker calculates one block of rows using columns of B."""
    first_row, rows, columns = job
    block = [
        [sum(x * y for x, y in zip(row, col)) for col in columns]
        for row in rows
    ]
    return first_row, block, os.getpid()


def parallel_product(a, b, requested_workers):
    """The master divides the work, collects blocks and restores row order."""
    check_dimensions(a, b)
    if requested_workers < 1:
        raise ValueError("Worker count must be positive.")

    workers = min(requested_workers, len(a), os.cpu_count() or 1, 61 if os.name == 'nt' else requested_workers)
    columns = tuple(zip(*b))  # Convert B into columns once, on the master.
    base, extra = divmod(len(a), workers)
    jobs = []
    offset = 0
    for index in range(workers):
        length = base + int(index < extra)
        jobs.append((offset, a[offset:offset + length], columns))
        offset += length

    result = [None] * len(a)
    report = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for first, block, pid in pool.map(calculate_block, jobs):
            result[first:first + len(block)] = block
            report.append((pid, first, first + len(block) - 1))

    return result, workers, report


def show_matrix(name, matrix):
    print(f"\n{name} ({len(matrix)} x {len(matrix[0])}):")
    for row in matrix:
        print(" ".join(f"{value:6}" for value in row))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4,
                        help="Maximum number of worker processes (default: 4)")
    parser.add_argument("--size", type=int,
                        help="Generate two square matrices of this size for benchmarking")
    args = parser.parse_args()
    if args.workers < 1 or (args.size is not None and args.size < 1):
        parser.error("Size and worker count must be positive.")

    if args.size is None:
        a = [[2, 1, 3], [4, 0, 2], [1, 5, 2], [3, 2, 1], [0, 1, 4]]
        b = [[1, 2], [3, 4], [5, 6]]
    else:
        rng = random.Random(42)  # Reproducible benchmark input.
        a = [[rng.randint(1, 9) for _ in range(args.size)] for _ in range(args.size)]
        b = [[rng.randint(1, 9) for _ in range(args.size)] for _ in range(args.size)]

    start = perf_counter()
    expected = serial_product(a, b)
    serial_time = perf_counter() - start

    start = perf_counter()
    actual, workers, report = parallel_product(a, b, args.workers)
    parallel_time = perf_counter() - start

    if max(len(a), len(a[0]), len(b[0])) <= 10:
        show_matrix("Matrix A", a)
        show_matrix("Matrix B", b)
        show_matrix("Product A x B", actual)
    else:
        print(f"\nMatrix dimensions: {len(a)} x {len(a[0])} and {len(b)} x {len(b[0])}")

    print("\nWorker allocation (zero-based row numbers):")
    for pid, first, last in report:
        print(f"  Process {pid}: rows {first} to {last}")

    speedup = serial_time / parallel_time
    print(f"\nConfigured workers : {workers}")
    print(f"Processes used     : {len({pid for pid, _, _ in report})}")
    print(f"Correctness        : {'PASS' if actual == expected else 'FAIL'}")
    print(f"Sequential time    : {serial_time:.6f} s")
    print(f"Parallel time      : {parallel_time:.6f} s")
    print(f"Speedup            : {speedup:.4f}x")
    print(f"Efficiency         : {100 * speedup / workers:.2f}%")
    if speedup < 1:
        print("Note: process startup and communication overhead can outweigh the benefit.")
    if actual != expected:
        raise RuntimeError("Parallel result differs from the reference result.")


if __name__ == "__main__":
    main()
