from stego_methods import lsb, lsb_matching, pvd


METHODS = {
    "LSB": lsb.embed,
    "LSB_MATCHING": lsb_matching.embed,
    "PVD": pvd.embed,
}


def embed_with_method(method_name: str, image, payload: float, seed: int = 42):
    if method_name not in METHODS:
        raise ValueError(f"Unknown method {method_name}")

    return METHODS[method_name](image, payload, seed)