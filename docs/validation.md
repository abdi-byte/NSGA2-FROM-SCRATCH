# ZDT1 comparison

Can the Python implementation recover the known front as closely as pymoo under the same evaluation budget? This experiment covers one continuous, unconstrained problem. It does not measure cybersecurity outcomes.

## Reproduce the comparison

From the repository root in a clean Python 3.12 environment, run

```bash
python -m pip install -r requirements-benchmark.txt
python -m experiments.benchmark
```

The command overwrites [the run table](../results/data/zdt1.csv). Each row records the engine, seed, number of objective evaluations, front size, distinct objective vectors, IGD, hypervolume and wall time in seconds. The two plot scripts separately export the seed-7 fronts alongside their PNGs.

## Protocol

- ZDT1 with 30 variables in [0, 1]. Seeds 0 through 29 for each engine. Random sampling and tie handling differ, so the same seed need not give identical populations.
- Each run evaluates 100 initial candidates and 200 batches of 100 offspring, for 20,100 evaluations. The pymoo run stops on evaluations to avoid generation-numbering differences.
- Both use rank followed by crowding distance, SBX with pair probability 0.9 and variable probability 0.5, and polynomial mutation with probability 1/30 per variable. Both distribution indices are 20. Duplicate elimination is disabled. Repeated objective vectors count towards population size but do not increase covered area.
- IGD averages the Euclidean distance from each of 1,001 points on the analytical front to its nearest returned solution. The points are equally spaced in the first objective. Lower is better.
- Hypervolume measures the union of dominated rectangles up to (1.1, 1.1). Higher is better.
- Six workers per batch, Python 3.12.16 and one OpenBLAS thread per worker. Timings include optimisation and front extraction and exclude metric calculation and plotting. Batches overlapped briefly. System load, initialisation and the custom engine's history storage affect times. Treat them as indicative.

## Results

Median with the 25th and 75th percentiles across 30 runs per engine.

| Engine | IGD | Hypervolume | Seconds |
| --- | --- | --- | --- |
| From scratch | 0.005421 (0.005158–0.005599) | 0.867682 (0.867404–0.868178) | 14.59 (14.18–15.31) |
| pymoo 0.6.2 | 0.005271 (0.005076–0.005474) | 0.868143 (0.867716–0.868702) | 1.51 (1.41–3.05) |

Both engines returned a median of 99 distinct objective vectors. pymoo had slightly better median quality scores and ran faster. The quality distributions overlap. These descriptive results do not establish equivalence or performance on other problems.
