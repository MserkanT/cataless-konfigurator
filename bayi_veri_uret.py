"""Bayi uygulamasının fiyat dosyasını ana parametrelerden üretir.
Kullanım: python3 bayi_veri_uret.py data/parametreler.json ../cataless-bayi/data/fiyatlar.json
Bayi dosyasında maliyet yoktur: her birim değer, gider oranları ve maliyet üzerine %15 Cataless kârı
dahil edilmiş 'taban fiyat' olarak yazılır."""
import json, sys
MIN_MARJ = 0.15
src, dst = sys.argv[1], sys.argv[2]
P = json.load(open(src))
rsum = sum(P["oranlar"].values())
K = (1 + rsum) * (1 + MIN_MARJ)
r = lambda x: round(x * K, 4)
alanlar = ["kasaKwh","bms","modul","bara","civata","kablo","pabuc","konn","makaron","ambalaj"]
out = {
  "surum": P["surum"], "guncelleme": P["guncelleme"],
  "c": round(1 + MIN_MARJ, 4),
  "sistemBolen": P["sistemBolen"],
  "hucreler": [{k: h[k] for k in ("kod","ad","kimya","tip","v","ah","max","min")} | {"b": r(h["fiyat"])} for h in P["hucreler"]],
  "aileler": {a: {k: r(v[k]) for k in alanlar} for a, v in P["aileler"].items()},
}
json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1)
print("yazıldı:", dst, "sürüm", out["surum"])
