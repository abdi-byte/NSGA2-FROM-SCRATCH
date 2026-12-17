![NSGA-II From Scratch — evolutionary multi-objective optimisation](docs/images/nsga2-banner.svg)

# NSGA-II From Scratch

A modular Python implementation of the **Non-dominated Sorting Genetic Algorithm II (NSGA-II)** for continuous multi-objective minimisation, developed as an educational research project.

The optimisation algorithm is implemented directly using NumPy, rather than delegated to a specialised optimisation library. The repository includes mathematical benchmark problems, visualisations, deterministic random seeds and automated correctness tests.

[![Tests](https://github.com/abdi-byte/NSGA2-FROM-SCRATCH/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/abdi-byte/NSGA2-FROM-SCRATCH/actions/workflows/tests.yml)

[Results](#experimental-results) · [Algorithm](#how-it-works) · [Quick start](#quick-start) · [Source code](#repository-structure) · [Study guide](docs/study-guide.md)

## Experimental results

### 01 — Toy optimisation problem

The objectives are to minimise f₁(x) = x² and f₂(x) = (x − 2)² for x ∈ [−1, 3]. Their minima occur at different values, so the optimal trade-offs lie at x ∈ [0, 2].

![Toy problem Pareto front showing the trade-off between two quadratic objectives](results/toy_pareto_front.png)

The red points represent the non-dominated solutions returned by the seed-7 experiment. The curve illustrates why a multi-objective optimiser returns a set of trade-offs instead of one universal optimum.

### 02 — ZDT1 benchmark

ZDT1 is a standard continuous bi-objective benchmark with a known analytical Pareto front. It is more challenging than the one-variable toy problem.

![ZDT1 experiment showing the computed front in red and the analytical reference front in black](results/zdt1_pareto_front.png)

The red points visually approach the analytical reference curve, f₂ = 1 − √f₁. This is encouraging qualitative evidence, not a quantitative claim of accuracy or superiority.

| Setting | Toy problem | ZDT1 |
| --- | ---: | ---: |
| Decision variables | 1 | 30 |
| Objectives | 2 | 2 |
| Population size | 80 | 100 |
| Generations | 100 | 200 |
| Random seed | 7 | 7 |

### 03 — Comparison with pymoo

Across 30 seeds on ZDT1, both implementations used 20,100 evaluations per run. The table shows medians.

| Implementation | IGD ↓ | Hypervolume ↑ | Wall time ↓ |
| --- | ---: | ---: | ---: |
| From scratch | 0.005421 | 0.867682 | 14.59 s |
| pymoo 0.6.2 | 0.005271 | 0.868143 | 1.51 s |

pymoo ran faster and had slightly better median scores. The quality distributions overlap. See the [protocol and quartiles](docs/validation.md) and [all 60 runs](results/data/zdt1.csv). Timing depends on hardware and system load.

## How it works

Multi-objective optimisation seeks solutions to conflicting objectives. For minimisation, A dominates B if A is no worse in every objective and strictly better in at least one. A Pareto-optimal solution has no feasible dominator; its objective vector lies on the Pareto front.

![NSGA-II workflow from population initialisation through genetic operators, elitist selection and final front](docs/images/nsga2-workflow.svg)

| Component | Role |
| --- | --- |
| Non-dominated sorting | Assigns candidates to successive Pareto fronts. |
| Crowding distance | Preserves diversity across each front. |
| Binary tournament | Prefers lower rank, then higher crowding distance. |
| Simulated binary crossover (SBX) | Recombines real-valued parent variables. |
| Polynomial mutation | Introduces bounded variation. |
| Environmental selection | Retains the best-ranked and most diverse candidates from parents and offspring. |

The optimiser uses a single seeded NumPy random generator for each run. Objectives are minimised; a maximisation objective can be negated when defining the objective function.

## Quick start

Use Python 3.11 or 3.12. For the pinned comparison environment use Python 3.12.

**macOS / Linux**

```bash
git clone https://github.com/abdi-byte/NSGA2-FROM-SCRATCH.git
cd NSGA2-FROM-SCRATCH
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
python -m experiments.toy_experiment
python -m experiments.zdt1_experiment
```

**Windows PowerShell**

```powershell
git clone https://github.com/abdi-byte/NSGA2-FROM-SCRATCH.git
cd NSGA2-FROM-SCRATCH
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest
python -m experiments.toy_experiment
python -m experiments.zdt1_experiment
```

The experiment scripts write PNG figures and CSV objective values to `results/`. GitHub Actions runs the test suite on Python 3.11 and 3.12.

### Use the optimiser

```python
from nsga2 import nsga2
from problems.toy_problem import toy_objectives

result = nsga2(
    toy_objectives,
    num_variables=1,
    num_objectives=2,
    bounds=[(-1.0, 3.0)],
    population_size=80,
    generations=100,
    seed=7,
)

for individual in result.first_front:
    print(individual.variables, individual.objectives)
```

The result contains the final population, its first non-dominated front and objective-value history.

## Repository structure

```text
nsga2/          # Optimisation engine
  algorithm.py  # Main evolutionary loop
  individual.py # Candidate representation
  dominance.py  # Pareto comparison
  sorting.py    # Non-dominated sorting
  crowding.py   # Diversity calculation
  selection.py  # Parent selection
  operators.py  # Crossover and mutation
problems/       # Toy and ZDT1 objective functions
experiments/    # Reproducible plotting scripts
tests/          # Unit and regression tests
results/        # Experiment figures
docs/           # Technical illustrations and study guide
.github/        # Automated test workflow
main.py         # Toy experiment entry point
```

## Research status

The project is an educational baseline for continuous, unconstrained minimisation. It is not yet a fully validated research-grade optimiser.

- [x] Implement the core NSGA-II algorithm.
- [x] Visualise the toy problem and ZDT1.
- [x] Add automated unit and regression tests.
- [x] Compare against pymoo using matched evaluation budgets.
- [x] Evaluate hypervolume, IGD, runtime and variation across multiple seeds.
- [ ] Expand benchmark coverage to more diverse Pareto fronts.

## References

Deb, K., Pratap, A., Agarwal, S. and Meyarivan, T. (2002). *A fast and elitist multiobjective genetic algorithm: NSGA-II*. IEEE Transactions on Evolutionary Computation, 6(2), 182–197. [DOI: 10.1109/4235.996017](https://doi.org/10.1109/4235.996017).

Zitzler, E., Deb, K. and Thiele, L. (2000). *Comparison of multiobjective evolutionary algorithms: empirical results*. Evolutionary Computation, 8(2), 173–195. [DOI: 10.1162/106365600568202](https://doi.org/10.1162/106365600568202).


## Licence

[MIT](LICENSE)
