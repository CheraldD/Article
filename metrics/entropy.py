import numpy as np


def compute(image: np.ndarray) -> float:
    hist, _ = np.histogram(image.flatten(), bins=256, range=(0, 256))
    prob = hist / hist.sum()

    prob = prob[prob > 0]  # убираем нули

    entropy = -np.sum(prob * np.log2(prob))
    return float(entropy)