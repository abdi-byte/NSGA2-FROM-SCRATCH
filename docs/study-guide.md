# NSGA-II study guide

Use this guide to revisit the existing implementation before extending it. Work through the mathematics, trace a small example by hand and then read the corresponding Python files.

| Stage | Read | Explain without notes |
| --- | --- | --- |
| 1. Problem and representation | [individual.py](../nsga2/individual.py), [toy_problem.py](../problems/toy_problem.py) | Decision variables versus objective values; why objectives conflict. |
| 2. Dominance | [dominance.py](../nsga2/dominance.py) | Why A=(1,4) and B=(2,3) do not dominate each other, but both dominate C=(3,5). |
| 3. Sorting | [sorting.py](../nsga2/sorting.py) | Domination counts, dominated sets and how the next front is revealed. |
| 4. Diversity | [crowding.py](../nsga2/crowding.py) | Normalised neighbour gaps, boundary points and constant objectives. |
| 5. Selection | [selection.py](../nsga2/selection.py) | Why rank is prioritised and crowding breaks ties. |
| 6. Genetic operators | [operators.py](../nsga2/operators.py) | How SBX and polynomial mutation create new candidates; bounds and eta. |
| 7. Full algorithm | [algorithm.py](../nsga2/algorithm.py) | The initial evaluation, offspring creation, elitist survivor selection and final front. |
| 8. Experiments | [toy_experiment.py](../experiments/toy_experiment.py), [zdt1_experiment.py](../experiments/zdt1_experiment.py) | What each plot demonstrates, and what it does not prove. |

## Hands-on checks

1. Rank A=(1,4), B=(2,3), C=(3,5), D=(4,1) and E=(5,6) by hand.
2. Calculate the crowding distance for an interior point on the first front.
3. Trace a single generation with a population of four candidates.
4. Run `python -m pytest` and explain at least one test per core component.
5. Run the toy problem with different population sizes and seeds. Explain the effect on the resulting front.
6. Derive the analytical ZDT1 front by setting the remaining decision variables to zero.

## Before extending the project

Confirm that you can describe every function in the core engine, explain why NSGA-II is elitist and distinguish correctness tests from empirical performance benchmarking. Review the [pymoo comparison](validation.md) and explain why equal evaluation budgets matter.
