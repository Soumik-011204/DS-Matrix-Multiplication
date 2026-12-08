Distributed Matrix Multiplication
Subject: Distributed Systems (CSE1817OE31)
Purpose: Internal Evaluation (IE) Assignment
Institution: Jorhat Engineering College
Overview
This project implements matrix multiplication using a master-worker approach in Python. The master divides the rows of matrix A among multiple worker processes. Each worker calculates its assigned part of the product, and the master combines the partial results in the correct order.

The program also performs sequential matrix multiplication to verify correctness and compare execution times.
Features
- Parallel computation using ProcessPoolExecutor.
- Balanced row-wise distribution among worker processes.
- Matrix dimension validation and automatic adjustment of worker count.
- Support for rectangular matrices and reproducible random square matrices.
- Correctness verification against the sequential implementation.
- Execution time, speedup and efficiency measurement.
Requirements
- Python 3.8 or later
- No external Python packages required
How to Run
Run the default example:
python distributed_matrix.py
Run with a custom worker count:
python distributed_matrix.py --workers 2
Generate two 200 x 200 matrices and benchmark with up to four workers:
python distributed_matrix.py --size 200 --workers 4
Use python3 instead of python if required by your system.
Working Principle
1. Validate the dimensions of matrices A and B.
2. Transpose matrix B so its columns can be accessed directly.
3. Divide the rows of matrix A into balanced blocks.
4. Assign the blocks to worker processes.
5. Calculate partial matrix products in parallel.
6. Collect the partial results and restore their original row order.
7. Compare the final result with the sequential result.
                Master Process
                      |
              Divide matrix A
                      |
         +------------+------------+
         |            |            |
      Worker 1     Worker 2     Worker 3
         |            |            |
      Block 1      Block 2      Block 3
         |            |            |
         +------------+------------+
                      |
              Combine results
                      |
              Final matrix C
Sample Output
For the default 5 x 3 and 3 x 2 input matrices, the product is:
Product A x B (5 x 2):
    20     26
    14     20
    26     34
    14     20
    23     28

Correctness        : PASS
The program also displays worker process IDs, assigned row ranges, execution times, speedup and efficiency. These values vary depending on the system and input size.
Performance Metrics
- Speedup: Sequential execution time / Parallel execution time
- Efficiency (%): (Speedup / Configured worker count) x 100
For small matrices, process creation and communication overhead may make parallel execution slower than sequential execution.
Project Structure
Distributed-Matrix-Multiplication/
├── distributed_matrix.py
└── README.md
Limitation
This implementation demonstrates the master-worker model using multiple processes on a single computer. It does not perform computation across separate network-connected computers.
