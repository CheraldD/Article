import numpy as np

def embed(image, payload, seed=None):
    if seed is not None:
        np.random.seed(seed)

    flat = image.flatten().astype(np.int32)
    total_pixels = flat.size
    n_bits = int(total_pixels * payload)

    if n_bits == 0:
        return image.copy()

    bits = np.random.randint(0, 2, n_bits)
    indices = np.random.choice(total_pixels, n_bits, replace=False)

    # Находим только те пиксели, которые реально нужно изменить
    pixels = flat[indices]
    mismatch_mask = (pixels & 1) != bits
    
    change_indices = indices[mismatch_mask]
    p_change = flat[change_indices]

    # Генерируем сдвиги +1 или -1 для всех изменяемых пикселей разом
    shifts = np.where(np.random.rand(len(p_change)) < 0.5, 1, -1)
    
    # Обработка краевых значений (0 и 255)
    shifts = np.where(p_change == 0, 1, shifts)
    shifts = np.where(p_change == 255, -1, shifts)

    # Применяем изменения
    flat[change_indices] += shifts

    return flat.astype(np.uint8).reshape(image.shape)