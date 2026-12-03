"""
İstatistik araçları (yalnızca standart kütüphane; scipy gerekmez).

  mcnemar_exact(b, c)     : eşleştirilmiş ikili sonuçlar için kesin (binom) McNemar, iki yönlü p
  wilson(k, n)            : oran için Wilson %95 güven aralığı
  cluster_bootstrap(...)  : soru düzeyinde kümelenmiş bootstrap ile doğruluk farkı CI'ı
  holm(pvals)             : Holm–Bonferroni düzeltilmiş p değerleri
"""
import math
import random


def _binom_cdf(k: int, n: int) -> float:
    return sum(math.comb(n, i) for i in range(0, k + 1)) / (2 ** n)


def mcnemar_exact(b: int, c: int) -> float:
    """b: baseline doğru → yöntem yanlış (broken), c: baseline yanlış → yöntem doğru (fixed)."""
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * _binom_cdf(min(b, c), n))


def wilson(k: int, n: int, z: float = 1.959964) -> tuple:
    if n == 0:
        return (None, None)
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def cluster_bootstrap(pairs: list, n_boot: int = 2000, seed: int = 42, alpha: float = 0.05) -> dict:
    """
    pairs: [(cluster_id, base_correct(0/1), method_correct(0/1)), ...] — küme = soru
    (aynı sorunun farklı modellerdeki sonuçları birlikte yeniden örneklenir).
    Dönüş: doğruluk farkının (yöntem − baseline, yüzde puan) noktası ve %95 CI'ı.
    """
    if not pairs:
        return {"delta_pp": None, "ci_low": None, "ci_high": None, "n_clusters": 0}
    clusters = {}
    for cid, b, m in pairs:
        s = clusters.setdefault(cid, [0, 0, 0])
        s[0] += b
        s[1] += m
        s[2] += 1
    ids = sorted(clusters)
    vals = [clusters[i] for i in ids]
    tot_n = sum(v[2] for v in vals)
    point = 100 * (sum(v[1] for v in vals) - sum(v[0] for v in vals)) / tot_n
    rng = random.Random(seed)
    k = len(vals)
    boots = []
    for _ in range(n_boot):
        sb = sm = sn = 0
        for _ in range(k):
            v = vals[rng.randrange(k)]
            sb += v[0]
            sm += v[1]
            sn += v[2]
        boots.append(100 * (sm - sb) / sn)
    boots.sort()
    lo = boots[int(math.floor(alpha / 2 * n_boot))]
    hi = boots[min(n_boot - 1, int(math.ceil((1 - alpha / 2) * n_boot)) - 1)]
    return {"delta_pp": point, "ci_low": lo, "ci_high": hi, "n_clusters": k}


def holm(pvals: dict) -> dict:
    """{ad: p} → {ad: Holm düzeltilmiş p} (monoton, ≤ 1)."""
    items = sorted(pvals.items(), key=lambda x: x[1])
    m = len(items)
    out, running = {}, 0.0
    for i, (name, p) in enumerate(items):
        adj = min(1.0, (m - i) * p)
        running = max(running, adj)
        out[name] = running
    return out
