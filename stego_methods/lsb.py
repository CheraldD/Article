import numpy as np

def embed(image, payload, seed=None):
    """
    LSB Replacement. Быстрая векторизованная реализация.
    """
    if seed is not None:
        np.random.seed(seed)

    flat = image.flatten() # Оставляем uint8
    total_pixels = flat.size
    n_bits = int(total_pixels * payload)

    if n_bits == 0:
        return image.copy()

    bits = np.random.randint(0, 2, n_bits, dtype=np.uint8)
    indices = np.random.choice(total_pixels, n_bits, replace=False)

    # Векторизованная замена LSB без циклов for
    flat[indices] = (flat[indices] & 0xFE) | bits

    return flat.reshape(image.shape)