import numpy as np


def compute(image: np.ndarray) -> float:
    x = image[:, :-1].flatten()
    y = image[:, 1:].flatten()

    if np.std(x) == 0 or np.std(y) == 0:
        return 0.0

    corr = np.corrcoef(x, y)[0, 1]
    return float(corr)