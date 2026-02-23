import numpy as np

def embed(image, payload, seed=None):
    """
    Классический PVD (Pixel Value Differencing).
    Внедряет реальную случайную информацию в разницу между пикселями.
    """
    if seed is not None:
        np.random.seed(seed)

    flat = image.flatten().astype(np.int32)
    total_pixels = flat.size
    n_pairs = total_pixels // 2
    
    # payload здесь — это доля пар пикселей, в которые мы внедряем данные (0.0 - 1.0)
    n_embed = int(n_pairs * payload)

    if n_embed == 0:
        return image.copy()

    # Выбираем случайные пары для внедрения
    pair_indices = np.random.choice(n_pairs, n_embed, replace=False)
    
    p1_idx = pair_indices * 2
    p2_idx = pair_indices * 2 + 1
    
    p1 = flat[p1_idx]
    p2 = flat[p2_idx]
    
    # Считаем разность между пикселями
    d = p1 - p2
    abs_d = np.abs(d)
    
    # Стандартные таблицы квантования PVD (Wu & Tsai)
    # Диапазоны: [0,7], [8,15], [16,31], [32,63], [64,127], [128,255]
    L_bounds = np.array([0, 8, 16, 32, 64, 128]) # Нижние границы диапазонов
    T = np.array([3, 3, 4, 5, 6, 7])             # Вместимость каждого диапазона (в битах)
    
    # Находим, в какой диапазон попадает каждая разница abs_d
    # np.searchsorted ищет индексы для вставки, отнимаем 1 чтобы получить индекс нижней границы
    range_idx = np.searchsorted(L_bounds, abs_d, side='right') - 1
    
    # Получаем нижнюю границу (l_i) и вместимость в битах (t_i) для каждой пары
    l_i = L_bounds[range_idx]
    t_i = T[range_idx]
    
    # ГЕНЕРАЦИЯ ИНФОРМАЦИИ:
    # Для каждой пары мы должны спрятать t_i бит. Это равносильно числу от 0 до (2^t_i - 1).
    # Генерируем массив таких чисел - это и есть наша секретная информация.
    max_b = (1 << t_i) # Эквивалент 2^t_i
    b = (np.random.random(n_embed) * max_b).astype(np.int32)
    
    # Вычисляем новую разницу d' (внедряем секретные данные b)
    d_prime_abs = l_i + b
    d_prime = np.where(d >= 0, d_prime_abs, -d_prime_abs)
    
    # Вычисляем, на сколько нужно изменить каждый пиксель
    diff = d - d_prime
    m1 = np.floor(diff / 2.0).astype(np.int32)
    m2 = np.ceil(diff / 2.0).astype(np.int32)
    
    # Обновляем пиксели
    new_p1 = p1 - m1
    new_p2 = p2 + m2
    
    # Обработка краевых эффектов (Fall Off Boundary). 
    # В классическом PVD такие пиксели должны пропускаться, но для целей оценки
    # стеганоанализа (RS, Chi2) мы просто обрезаем их по диапазону [0, 255].
    flat[p1_idx] = np.clip(new_p1, 0, 255)
    flat[p2_idx] = np.clip(new_p2, 0, 255)
    
    return flat.astype(np.uint8).reshape(image.shape)