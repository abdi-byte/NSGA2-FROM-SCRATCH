"""Reproduce the ZDT1 comparison with python -m experiments.benchmark."""
import csv
from pathlib import Path
from time import perf_counter

import numpy as np

from nsga2 import nsga2
from problems.zdt1 import zdt1_objectives

DATA = Path(__file__).resolve().parents[1] / "results" / "data"
N, D, STEPS = 100, 30, 200
BUDGET = N * (STEPS + 1)


def custom(seed):
    result = nsga2(zdt1_objectives, D, 2, [(0., 1.)] * D, N, STEPS, seed=seed)
    return np.array([i.objectives for i in result.first_front])


def measure(job):
    name, seed = job
    run = custom if name == "custom" else reference_runner()
    start = perf_counter()
    front = run(seed)
    elapsed = perf_counter() - start
    from .metrics import igd, hypervolume
    return [name, seed, BUDGET, len(front), len(np.unique(front, axis=0)),
            igd(front), hypervolume(front), round(elapsed, 4)]


def reference_runner():
    from pymoo.algorithms.moo.nsga2 import NSGA2
    from pymoo.operators.crossover.sbx import SBX
    from pymoo.operators.mutation.pm import PM
    from pymoo.optimize import minimize
    from pymoo.problems import get_problem

    def run(seed):
        algorithm = NSGA2(
            pop_size=N, eliminate_duplicates=False,
            crossover=SBX(prob=0.9, prob_var=0.5, eta=20),
            mutation=PM(prob=1., prob_var=1 / D, eta=20),
        )
        algorithm.tournament_type = "comp_by_rank_and_crowding"
        result = minimize(get_problem("zdt1", n_var=D), algorithm,
                          ("n_eval", BUDGET), seed=seed)
        assert result.algorithm.evaluator.n_eval == BUDGET
        return result.F

    return run


def main():
    from multiprocessing import Pool
    DATA.mkdir(exist_ok=True, parents=True)
    with Pool(6) as pool, (DATA / "zdt1.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["engine", "seed", "evaluations", "size", "unique",
                         "igd", "hypervolume", "seconds"])
        for engine in ("custom", "pymoo"):
            for row in pool.imap(measure, [(engine, i) for i in range(30)]):
                writer.writerow(row)
                stream.flush()


if __name__ == "__main__":
    main()
