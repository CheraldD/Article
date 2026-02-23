import os
import json
from PIL import Image
from concurrent.futures import ThreadPoolExecutor, as_completed

from experiment.image_loader import load_images_from_folder
from experiment.embedder import embed_with_method, METHODS
from experiment.analyzer import analyze_image, save_results
from experiment.aggregator import aggregate_results
from reporting.plotter import plot_metric_vs_payload, plot_per_image, plot_original_metrics
from reporting.exporter import save_text_report, save_excel_report

ORIGINAL_PATH = "data/originals"
STEGO_PATH = "data/stego"
RAW_RESULTS_PATH = "results/tables/raw_results.json"
AGG_RESULTS_PATH = "results/tables/aggregated.csv"
PLOTS_PATH = "results/aggregated"
REPORTS_DIR = "results/reports"

PAYLOADS = [0.25, 0.50, 0.75]


def process_image(img_tuple):
    """
    Полный пайплайн для одного изображения:
    - внедрение инфы
    - расчет метрик
    - сохранение stego-изображений
    """
    img_name, img = img_tuple
    results = {img_name: {}}

    for method_name in METHODS.keys():
        results[img_name][method_name] = {}

        for payload in PAYLOADS:
            stego = embed_with_method(method_name, img, payload)

            # анализ
            metrics = analyze_image(img, stego)
            results[img_name][method_name][str(payload)] = metrics

            # сохранение stego
            os.makedirs(STEGO_PATH, exist_ok=True)
            stego_filename = f"{img_name.split('.')[0]}_{method_name}_{int(payload*100)}.png"
            stego_path = os.path.join(STEGO_PATH, stego_filename)
            Image.fromarray(stego).save(stego_path)

    return results


def main():
    images = load_images_from_folder(ORIGINAL_PATH)
    images_list = list(images.items())

    all_results = {}

    n_threads = 3  # 1 поток = полный пайплайн для 3 фото (можно менять)
    print(f"Starting experiment with {n_threads} threads...\n")

    with ThreadPoolExecutor(max_workers=n_threads) as executor:
        futures = {executor.submit(process_image, img): img[0] for img in images_list}

        for i, future in enumerate(as_completed(futures), start=1):
            img_results = future.result()
            all_results.update(img_results)
            print(f"[{i}/{len(images_list)}] Processed {list(img_results.keys())[0]}")

    # --- Сохраняем результаты ---
    save_results(all_results, RAW_RESULTS_PATH)

    # --- Агрегация ---
    df, grouped = aggregate_results(all_results)
    os.makedirs("results/tables", exist_ok=True)
    df.to_csv("results/tables/per_image_metrics.csv", index=False)
    grouped.to_csv(AGG_RESULTS_PATH, index=False)

    # --- Построение графиков ---
    metrics_to_plot = [
        "chi2_stego",
        "entropy_stego",
        "correlation_stego",
        "rs_difference_stego",
    ]
    for metric in metrics_to_plot:
        plot_metric_vs_payload(grouped, metric, PLOTS_PATH)
    # 2. НОВОЕ: Графики для каждой отдельной фотографии
    PER_IMAGE_PLOTS_PATH = "results/per_image"
    plot_per_image(df, PER_IMAGE_PLOTS_PATH)
    
    ORIGINALS_PLOTS_PATH = "results/originals_metrics"
    plot_original_metrics(df, ORIGINALS_PLOTS_PATH)

    # Сохраняем TXT-отчет
    txt_path = os.path.join(REPORTS_DIR, "detailed_metrics_report.txt")
    save_text_report(df, txt_path)
    
    # Сохраняем Excel-отчет
    excel_path = os.path.join(REPORTS_DIR, "detailed_metrics_report.xlsx")
    save_excel_report(df, excel_path)

    print("\nExperiment completed! All stego images saved in 'data/stego'.")


if __name__ == "__main__":
    main()