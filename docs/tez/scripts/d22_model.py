"""Çizelge 4.5: D22'nin G1-G3 aşamalarında model bazındaki sonuçları (keşifsel).
Veri: docs/reports/tez_d22_model/d22_model.csv (lab_results; aynı deneyin B00'ı ile eşli)."""
import csv, collections, json, random, pathlib
K = pathlib.Path(__file__).resolve().parents[3] / 'docs/reports/tez_d22_model'
M = [('openai/gpt-5.2', 'GPT-5.2'), ('meta/llama-4-scout', 'Llama-4-Scout'), ('deepseek/deepseek-r1', 'DeepSeek-R1')]


def hesapla():
    R = list(csv.DictReader(open(K / 'd22_model.csv', encoding='utf-8'))); o = []
    for faz, ad in (('PG1', 'G1 (zor sorular)'), ('PG2', 'G2'), ('PG3', 'G3')):
        for m, mad in M:
            v = sorted((r for r in R if r['faz'] == faz and r['model'] == m), key=lambda r: int(r['question_id']))
            assert len({r['question_id'] for r in v}) == len(v)
            s = [int(r['d22']) - int(r['b00']) for r in v]; n = len(s); rnd = random.Random(42)
            b = sorted(100 * sum(rnd.choices(s, k=n)) / n for _ in range(10000))
            o.append(dict(asama=ad, model=mad, soru=n, b00=sum(int(r['b00']) for r in v), d22=sum(int(r['d22']) for r in v),
                          duzelen=s.count(1), bozulan=s.count(-1), fark=round(100 * sum(s) / n, 1), ga=[round(b[249], 1), round(b[9749], 1)]))
    return o


if __name__ == '__main__':
    o = hesapla(); (K / 'sonuc.json').write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding='utf-8')
    for r in o: print(r)
