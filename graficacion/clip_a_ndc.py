"""División de perspectiva: (x, y, z, w) -> (x/w, y/w, z/w)."""


def clip_a_ndc(clip):
    x, y, z, w = clip
    if w <= 1e-12:
        return None
    return x / w, y / w, z / w
