import os
import matplotlib.pyplot as plt


def plot_metric_vs_payload(grouped_df, metric_name, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    methods = grouped_df["method"].unique()

    plt.figure()

    for method in methods:
        subset = grouped_df[grouped_df["method"] == method]

        payloads = subset["payload"]
        means = subset[(metric_name, "mean")]
        stds = subset[(metric_name, "std")]

        plt.errorbar(payloads, means, yerr=stds, marker="o", label=method)

    plt.xlabel("Payload")
    plt.ylabel(metric_name)
    plt.legend()
    plt.grid(True)

    filename = f"{metric_name}_vs_payload.png"
    plt.savefig(os.path.join(output_dir, filename))
    plt.close()

def plot_per_image(df, output_dir):
    """
    Строит графики метрик для каждого отдельного изображения.
    Создает подпапки для каждого фото в директории output_dir.
    """
    os.makedirs(output_dir, exist_ok=True)
    
    images = df["image"].unique()
    methods = df["method"].unique()
    metrics = ["chi2_stego", "entropy_stego", "correlation_stego", "rs_difference_stego"]

    for img in images:
        # Создаем папку для конкретной картинки (например, results/per_image/photo_1)
        img_name = img.split('.')[0]
        img_dir = os.path.join(output_dir, img_name)
        os.makedirs(img_dir, exist_ok=True)
        
        # Выбираем данные только для этого фото
        img_data = df[df["image"] == img]
        
        for metric in metrics:
            plt.figure()
            for method in methods:
                subset = img_data[img_data["method"] == method]
                # Сортируем по payload для правильного отображения линии
                subset = subset.sort_values(by="payload")
                plt.plot(subset["payload"], subset[metric], marker="o", label=method)

            plt.xlabel("Payload")
            plt.ylabel(metric)
            plt.title(f"{metric} (Image: {img})")
            plt.legend()
            plt.grid(True)
            
            filename = f"{metric}_vs_payload.png"
            plt.savefig(os.path.join(img_dir, filename))
            plt.close()
def plot_original_metrics(df, output_dir):
    """
    Строит столбчатые диаграммы метрик для ВСЕХ оригинальных изображений.
    Позволяет сравнить исходные контейнеры между собой.
    """
    os.makedirs(output_dir, exist_ok=True)
    base_metrics = ["chi2", "entropy", "correlation", "rs_difference"]

    # Поскольку в df для каждого фото много строк (разные методы/payload),
    # нам достаточно взять по одной строке для каждого уникального изображения.
    orig_df = df.drop_duplicates(subset=["image"])

    for base_metric in base_metrics:
        plt.figure(figsize=(10, 6)) # Делаем график чуть шире, чтобы влезли названия
        
        col_name = f"{base_metric}_original"
        
        images = orig_df["image"]
        values = orig_df[col_name]

        # Строим столбчатую диаграмму
        plt.bar(images, values, color='teal', edgecolor='black', alpha=0.7)
        
        # Поворачиваем подписи оси X, чтобы названия файлов не наезжали друг на друга
        plt.xticks(rotation=45, ha='right', fontsize=8)
        
        plt.xlabel("Оригинальные изображения")
        plt.ylabel(base_metric.capitalize())
        plt.title(f"Значения {base_metric.capitalize()} для исходных фото")
        
        # Автоматически подгоняем отступы
        plt.tight_layout()

        filename = f"{base_metric}_originals.png"
        plt.savefig(os.path.join(output_dir, filename))
        plt.close()