import json
import os
from metrics import chi_square, entropy, correlation, rs_analysis


def analyze_image(original, stego):
    return {
        "chi2_original": chi_square.compute(original),
        "chi2_stego": chi_square.compute(stego),

        "entropy_original": entropy.compute(original),
        "entropy_stego": entropy.compute(stego),

        "correlation_original": correlation.compute(original),
        "correlation_stego": correlation.compute(stego),

        "rs_original": rs_analysis.compute(original),
        "rs_stego": rs_analysis.compute(stego),
    }


def save_results(results: dict, path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w") as f:
        json.dump(results, f, indent=4)