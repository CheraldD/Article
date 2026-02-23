import numpy as np
from scipy.stats import chisquare


def compute(image: np.ndarray) -> float:
    hist, _ = np.histogram(image.flatten(), bins=256, range=(0, 256))

    even = hist[0::2]
    odd = hist[1::2]

    observed = even + odd
    expected = np.full_like(observed, observed.mean())

    chi2, _ = chisquare(observed, expected)

    return float(chi2)