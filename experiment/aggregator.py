import numpy as np
import pandas as pd


def aggregate_results(raw_results: dict):
    rows = []

    for img_name, methods in raw_results.items():
        for method_name, payloads in methods.items():
            for payload, metrics in payloads.items():
                row = {
                    "image": img_name,
                    "method": method_name,
                    "payload": float(payload),

                    # --- Добавляем метрики оригиналов ---
                    "chi2_original": metrics["chi2_original"],
                    "entropy_original": metrics["entropy_original"],
                    "correlation_original": metrics["correlation_original"],
                    "rs_difference_original": metrics["rs_original"]["difference"],

                    # --- Оставляем метрики стего ---
                    "chi2_stego": metrics["chi2_stego"],
                    "entropy_stego": metrics["entropy_stego"],
                    "correlation_stego": metrics["correlation_stego"],
                    "rs_difference_stego": metrics["rs_stego"]["difference"],
                }
                rows.append(row)

    df = pd.DataFrame(rows)

    df["correlation_diff"] = df["correlation_original"] - df["correlation_stego"]
    df["entropy_diff"] = df["entropy_stego"] - df["entropy_original"] 
    df["chi2_diff"] = df["chi2_stego"] - df["chi2_original"]
    # Указываем, какие колонки мы хотим усреднять 
    # (добавили сюда и оригиналы, и стего)
    metrics_cols = [
        "chi2_original", "entropy_original", "correlation_original", "rs_difference_original",
        "chi2_stego", "entropy_stego", "correlation_stego", "rs_difference_stego",
        "correlation_diff", "entropy_diff", "chi2_diff" # <--- Добавили сюда
    ]

    grouped = (
        df
        .groupby(["method", "payload"])[metrics_cols]
        .agg(["mean", "std"])
        .reset_index()
    )

    return df, grouped