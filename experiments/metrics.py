"""Two-objective minimisation metrics for ZDT1."""
import numpy as np


def igd(front):
    """Mean distance from 1,001 analytical reference points to the nearest solution."""
    x = np.linspace(0., 1., 1001)
    ref = np.column_stack((x, 1. - np.sqrt(x)))
    return np.linalg.norm(ref[:, None, :] - np.asarray(front), axis=2).min(axis=1).mean()


def hypervolume(front, reference=(1.1, 1.1)):
    """Area of the union of rectangles ending at a fixed reference point."""
    right, top = reference
    area = 0.
    for x, y in sorted(map(tuple, front)):
        if x < right and y < top:
            area += (right - x) * (top - y)
            top = y
    return area
