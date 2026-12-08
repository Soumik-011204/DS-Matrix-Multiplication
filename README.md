# Distributed Matrix Multiplication

**Subject:** Distributed Systems (CSE1817OE31)  
**Purpose:** Internal Evaluation (IE) Assignment  
**Institution:** Jorhat Engineering College

## Overview

This project implements matrix multiplication using a master-worker approach in Python. The master process divides the rows of matrix A among multiple worker processes. Each worker computes its assigned portion, and the master combines the partial results to generate the final matrix.

The program also performs sequential matrix multiplication to verify correctness and compare execution times.

## Features

- Parallel computation using ProcessPoolExecutor.
- Balanced workload distribution among workers.
- Matrix dimension validation.
- Automatic worker count adjustment.
- Support for rectangular and randomly generated matrices.
- Sequential and parallel execution comparison.
- Speedup and efficiency calculation.
- Result verification.

## Requirements

- Python 3.8 or later.
- No external libraries required.

## How to Run

Run the default example:

```bash
python distributed_matrix.py
```

Run with two workers:

```bash
python distributed_matrix.py --workers 2
```

Run with larger matrices:

```bash
python distributed_matrix.py --size 200 --workers 4
```

## Working Principle

1. Validate the dimensions of matrices A and B.
2. Transpose matrix B.
3. Divide matrix A into balanced row blocks.
4. Assign each block to a worker process.
5. Perform matrix multiplication in parallel.
6. Collect and combine the partial results.
7. Verify the result using sequential multiplication.
8. Calculate execution time, speedup and efficiency.

## System Architecture

```text
              Master Process
                    |
            Divide Matrix A
                    |
       +------------+------------+
       |            |            |
    Worker 1     Worker 2     Worker 3
       |            |            |
    Block 1      Block 2      Block 3
       |            |            |
       +------------+------------+
                    |
            Combine Results
                    |
             Final Matrix C
```

## Performance Metrics

- Speedup = Sequential Time / Parallel Time
- Efficiency = (Speedup / Configured Worker Count) × 100

Execution time depends on matrix size, processor performance
and the number of workers.

For smaller matrices, multiprocessing overhead may result
in slower execution than sequential multiplication.

## Project Structure

```text
Distributed-Matrix-Multiplication/
├── distributed_matrix.py
└── README.md
```

## Limitation

This implementation demonstrates distributed computation
using multiple worker processes on a single computer rather
than separate network-connected computers.

## Conclusion

This project demonstrates the master-worker architecture,
parallel processing, workload distribution, result aggregation
and performance evaluation using Python.
