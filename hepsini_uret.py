"""Üretim Planlama kataloğundan (katalog/v1 JSON dökümü) tüm web dosyalarını yeniden üretir.
Kullanım (GitHub klasöründe): python3 cataless-konfigurator/hepsini_uret.py <katalog.json> <sürüm>
- cataless-konfigurator/data/parametreler.json : aile ortalamaları (reçetelerden), hücre fiyatları
- cataless-bayi/data/fiyatlar.json            : bayi_veri_uret.py ile
- cataless-bayi/data/standart.json            : b = malzeme × (1 + gider %20) × 1,05
Satıcı ve VT dosyaları için ayrıca cataless-bayi/scripts altındaki betikler çalıştırılır."""
import json, sys, subprocess, datetime
kat, surum = sys.argv[1], sys.argv[2]
K = json.load(open(kat)); M = {m["id"]: m for m in K["malzemeler"]}
P = json.load(open("cataless-konfigurator/data/parametreler.json"))
S = json.load(open("cataless-bayi/data/standart.json")); SU = {u["id"]: u for u in S["urunler"]}
rsum = sum(P["oranlar"].values())
G = {"Kasa ve Mekanik Parçalar": "kasaKwh", "BMS ve Elektronik": "bms", "Modül Montaj Malzemeleri": "modul", "Alüminyum Baralar": "bara",
     "Cıvata, Somun ve Pul": "civata", "Güç ve Sinyal Kabloları": "kablo", "Kablo Pabuçları ve Uçları": "pabuc", "Konnektör ve Soketler": "konn",
     "Makaron, Rakor ve Kablo Koruma": "makaron", "Ambalaj ve Etiket": "ambalaj"}
FAM = {"FORKLIFT": "FORKLIFT", "TRANSPALET": "TRANSPALET", "MANLIFT / TEMİZLİK": "MANLIFT", "ESS": "ESS", "E-BIKE": "E-BIKE"}
acc = {}
for p in K["urunler"]:
    u = SU[p["id"]]; g = {}
    for i, q in p["recete"].items():
        m = M[i]; k = G.get(m["grup"])
        if k: g[k] = g.get(k, 0) + q * (m["fiyat"] or 0)
    d = {k: g.get(k, 0) for k in G.values()}
    d["kasaKwh"] /= u["kwh"]; d["bara"] /= u["kwh"]; d["modul"] /= (u["hucreAdet"] or 1)
    acc.setdefault(FAM[p["grup"]], []).append(d); acc.setdefault("TÜMÜ", []).append(d)
    mal = sum(q * (M[i]["fiyat"] or 0) for i, q in p["recete"].items())
    u["b"] = round(mal * (1 + rsum) * 1.05, 4)
for f, L in acc.items():
    P["aileler"].setdefault(f, {}).update({k: round(sum(x[k] for x in L) / len(L), 4) for k in G.values()})
HK = {"LF105": "m001", "LF304": "m002", "LF100LA": "m003", "CALB72": "m005", "NMC21700-5": "m004"}
for h in P["hucreler"]:
    if h["kod"] in HK and M[HK[h["kod"]]]["fiyat"]: h["fiyat"] = M[HK[h["kod"]]]["fiyat"]
P["surum"] = surum; P["guncelleme"] = datetime.date.today().isoformat()
P["kaynak"] = f"CATALESS Üretim Planlama reçeteleri ve malzeme fiyatları ({len(K['urunler'])} ürün, {len(K['malzemeler'])} malzeme), {P['guncelleme']} itibarıyla"
P["not"] = "Reçeteler: REÇETELER SON HALİ.xlsx (14.12.2026). Fiyatı girilmemiş yeni kalemler 0 sayılır."
json.dump(P, open("cataless-konfigurator/data/parametreler.json", "w"), ensure_ascii=False, indent=1)
S["surum"] = surum; json.dump(S, open("cataless-bayi/data/standart.json", "w"), ensure_ascii=False, indent=1)
subprocess.run(["python3", "cataless-konfigurator/bayi_veri_uret.py", "cataless-konfigurator/data/parametreler.json", "cataless-bayi/data/fiyatlar.json"], check=True)
eks = sorted({M[i]["ad"] for p in K["urunler"] for i in p["recete"] if M[i]["fiyat"] is None})
print("fiyatı olmayan, reçetede kullanılan:", len(eks))
for u in S["urunler"]: print(f'{u["id"]} {u["ad"][:30]:30} maliyet {u["b"]/1.05:9.2f}  bayi görür {u["b"]:9.2f}')
