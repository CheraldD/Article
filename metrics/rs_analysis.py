import numpy as np

def compute(image: np.ndarray) -> dict:
    flat = image.flatten().astype(np.int32)
    block_size = 4
    
    # Обрезаем хвост, не кратный 4
    limit = len(flat) - (len(flat) % block_size)
    blocks = flat[:limit].reshape(-1, block_size)

    # Векторизованная функция дискриминации (считаем разницы внутри каждого блока по строкам)
    def calc_f(b):
        return np.sum(np.abs(np.diff(b, axis=1)), axis=1)

    f_original = calc_f(blocks)
    
    # Инвертируем LSB во всех блоках сразу (как в вашем оригинальном коде)
    blocks_flipped = blocks ^ 1
    f_flipped = calc_f(blocks_flipped)

    # Считаем R и S массово
    R = np.sum(f_flipped > f_original)
    S = np.sum(f_flipped < f_original)

    total = R + S
    if total == 0:
        return {"R": 0, "S": 0, "difference": 0}

    return {
        "R": float(R / total),
        "S": float(S / total),
        "difference": float((R - S) / total)
    }