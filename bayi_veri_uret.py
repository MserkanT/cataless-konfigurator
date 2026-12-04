"""Bayi uygulamasının fiyat dosyasını ana parametrelerden üretir.
Kullanım: python3 bayi_veri_uret.py data/parametreler.json ../cataless-bayi/data/fiyatlar.json
Bayi dosyasında her birim değer = maliyet (gider oranları dahil) × (1 + GIZLI_KAR).
Bayi bunu "Cataless maliyeti" olarak görür; anlaşılan sektör oranı bunun üstüne eklenir (c = 1)."""
import json, sys
GIZLI_KAR = 0.05
src, dst = sys.argv[1], sys.argv[2]
P = json.load(open(src))
rsum = sum(P["oranlar"].values())
K = (1 + rsum) * (1 + GIZLI_KAR)
r = lambda x: round(x * K, 4)
alanlar = ["kasaKwh","bms","modul","bara","civata","kablo","pabuc","konn","makaron","ambalaj"]
out = {
  "surum": P["surum"], "guncelleme": P["guncelleme"],
  "c": 1.0,
  "sistemBolen": P["sistemBolen"],
  "hucreler": [{k: h[k] for k in ("kod","ad","kimya","tip","v","ah","max","min")} | {"b": r(h["fiyat"])} for h in P["hucreler"]],
  "aileler": {a: {k: r(v[k]) for k in alanlar} for a, v in P["aileler"].items()},
}
json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1)
print("yazıldı:", dst, "sürüm", out["surum"])
