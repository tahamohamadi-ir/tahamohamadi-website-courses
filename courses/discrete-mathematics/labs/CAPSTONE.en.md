# Discrete mathematics capstones

## Project 1 — Dependency graph
Synthetic data: A=2, B=3, C=4, D=2, E=3, F=1; edges A→C, A→D, B→D, C→E, D→E, E→F. Unlimited processors and deterministic durations. Create a JSON input; draw graph and ES/EF/LS/LF table; implement Kahn, cycle detection, critical path and slack; test C duration changes and addition of F→A. Independently validate a small DAG by enumerating orders or paths. Expected T=10 and slack of D and B each 1; C=6 gives T=12. Explain resource and real concurrency limitations.

## Project 2 — 0/1 knapsack
Synthetic A=(2,3), B=(3,4), C=(4,6), D=(5,8), weight/value pairs. Capacity 7. Implement DP table and reconstruction, exhaustive search and ratio greedy; compare capacities 0 through 10; capacity 6 refutes greedy (8 versus 9). Capacity 7 optimum 11 with A,D. Analyze complexity relative to binary input size; distinguish hypothetical feature scores from real model accuracy.

## Submission and rubric (100 marks per project)
- Formulation and assumptions: 20
- Correctness proof and complexity: 25
- Readable, reproducible code (README, input, run command): 25
- Independent testing, boundaries and inspectable output: 20
- Visualization and limitations: 10

Attempt independently before consulting capstone_lab.py. Document your own implementation and output. Data are instructional.
