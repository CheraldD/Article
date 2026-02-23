import os
import pandas as pd

def save_text_report(df: pd.DataFrame, output_path: str):
    """
    Генерирует красиво отформатированный текстовый файл (.txt)
    со всеми метриками, сгруппированными по изображениям.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n")
        f.write(" " * 20 + "ПОДРОБНЫЙ ОТЧЕТ ПО МЕТРИКАМ СТЕГАНОАНАЛИЗА\n")
        f.write("=" * 80 + "\n\n")

        # Получаем список уникальных изображений
        images = df["image"].unique()

        for img in sorted(images):
            f.write(f"ИЗОБРАЖЕНИЕ: {img}\n")
            f.write("-" * 80 + "\n")

            # Выбираем данные только для этого фото
            img_data = df[df["image"] == img]
            
            # Берем метрики оригинала (они одинаковые для всех строк этого фото)
            orig = img_data.iloc[0]
            
            f.write("[ОРИГИНАЛ]\n")
            f.write(f"  Chi-Square:               {orig['chi2_original']:>10.4f}\n")
            f.write(f"  Entropy:                  {orig['entropy_original']:>10.4f}\n")
            f.write(f"  Correlation:              {orig['correlation_original']:>10.4f}\n")
            f.write(f"  RS Analysis (Difference): {orig['rs_difference_original']:>10.6f}\n\n")

            f.write("[СТЕГО-ИЗОБРАЖЕНИЯ]\n")
            methods = img_data["method"].unique()
            
            for method in sorted(methods):
                f.write(f"  Метод: {method}\n")
                
                # Сортируем по payload по возрастанию
                method_data = img_data[img_data["method"] == method].sort_values(by="payload")
                
                for _, row in method_data.iterrows():
                    p = row['payload']
                    c2 = row['chi2_stego']
                    ent = row['entropy_stego']
                    corr = row['correlation_stego']
                    rs = row['rs_difference_stego']
                    
                    # Форматируем строку с фиксированной шириной колонок
                    f.write(f"    Payload: {p:.2f} | "
                            f"Chi2: {c2:>10.4f} | "
                            f"Entropy: {ent:>8.4f} | "
                            f"Corr: {corr:>8.4f} | "
                            f"RS: {rs:>9.6f}\n")
                f.write("\n")
            
            f.write("=" * 80 + "\n\n")


def save_excel_report(df: pd.DataFrame, output_path: str):
    """
    Генерирует Excel-файл (.xlsx) с удобным порядком колонок.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Задаем логичный порядок колонок (чтобы оригинал и стего были рядом)
    cols_order = [
        "image", "method", "payload",
        "chi2_original", "chi2_stego",
        "entropy_original", "entropy_stego",
        "correlation_original", "correlation_stego",
        "rs_difference_original", "rs_difference_stego"
    ]
    
    # Перестраиваем датафрейм и сортируем
    df_sorted = df[cols_order].sort_values(by=["image", "method", "payload"])
    
    try:
        # Пытаемся сохранить в Excel. Требуется библиотека openpyxl
        df_sorted.to_excel(output_path, index=False)
    except ModuleNotFoundError:
        print("\n[ВНИМАНИЕ] Для сохранения в Excel нужна библиотека 'openpyxl'.")
        print("Установите её командой: pip install openpyxl")
        print("Excel файл не был сохранен, но TXT отчет сгенерирован успешно.\n")