import numpy as np
import pytest

from experiments.metrics import hypervolume, igd
from nsga2.algorithm import environmental_selection, nsga2
from nsga2.individual import Individual
from nsga2.operators import polynomial_mutation, simulated_binary_crossover
from nsga2.sorting import fast_non_dominated_sort
from problems.zdt1 import zdt1_objectives


def test_zdt1_reference_and_penalty():
    assert zdt1_objectives([.25] + [0.] * 29) == [.25, .5]
    assert zdt1_objectives([0., 1.]) == [0., 10.]


def test_duplicates_share_rank_and_extremes_survive():
    points = [Individual([x], [x, 4 - x]) for x in [2, 0, 1, 2, 4]]
    assert len(fast_non_dominated_sort(points)[0]) == 5
    assert {i.variables[0] for i in environmental_selection(points, 2)} == {0, 4}


def test_fixed_variable_and_evaluation_budget():
    calls = []

    def objective(x):
        calls.append(x[0])
        return [x[1], 1 - x[1]]

    nsga2(objective, 2, 2, [(3, 3), (0, 1)], 9, 5, mutation_probability=1., seed=3)
    assert calls == [3.] * 54


def test_zero_probabilities():
    bounds = [(0., 1.)]
    rng = np.random.default_rng(1)
    assert polynomial_mutation([.4], bounds, rng, 0.) == [.4]
    assert simulated_binary_crossover([.2], [.9], bounds, rng, 0.) == ([.2], [.9])


def test_metrics_with_duplicates_and_outside_points():
    assert hypervolume([[0, .5], [.5, 0], [.5, 0], [2, 0]], (1, 1)) == .75
    x = np.linspace(0., 1., 1001)
    assert igd(np.column_stack((x, 1 - np.sqrt(x)))) == pytest.approx(0.)


def test_small_zdt1_run_converges():
    result = nsga2(zdt1_objectives, 3, 2, [(0., 1.)] * 3, 40, 40, seed=7)
    final = igd([i.objectives for i in result.first_front])
    assert final < .05
    assert final < igd(result.history[0])
