"""Üretim Planlama kataloğundan standart ürün maliyetlerini hesaplar.
maliyet = malzeme × (1 + gider oranları toplamı)   (Üretim Planlama ile aynı)
Çıktılar: iç (maliyet dökümlü) ve bayi dosyası.
Bayi dosyasında b = maliyet × (1 + GIZLI_KAR): bayi bunu "Cataless maliyeti" olarak görür,
anlaşılan oran (ör. %16) doğrudan bunun üstüne eklenir (c = 1, taban yok)."""
import json, sys, re
GIZLI_KAR = 0.05
K = json.load(open(sys.argv[1])); surum = sys.argv[2]; ic_out, bayi_out = sys.argv[3], sys.argv[4]
M = {m[0]: dict(id=m[0], ad=m[1], grup=m[2], birim=m[3], fiyat=m[4], durum=m[5]) for m in K["malzemeler"]}
rsum = sum(K["oranlar"].values())
HUCRE = {"m001":(3.2,105),"m002":(3.2,304),"m003":(3.2,100),"m005":(3.2,72),"m004":(3.6,5)}
ic, bayi = [], []
for p in K["urunler"]:
    gr, mal, tah, eks, kwh, hucre = {}, 0, 0, 0, 0, None
    for mid, q in p["recete"].items():
        m = M[mid]; t = q * (m["fiyat"] or 0); mal += t
        gr[m["grup"]] = gr.get(m["grup"], 0) + t
        if m["fiyat"] is None: eks += 1
        elif m["durum"] == "tahmini": tah += 1
        if mid in HUCRE: v, ah = HUCRE[mid]; kwh += q * v * ah / 1000; hucre = (m["ad"].split("Hücre ")[-1], q)
    mal_r = round(mal, 2); maliyet = mal * (1 + rsum)
    vm = re.search(r"(\d+)V", p["ad"]); am = re.search(r"(\d+)Ah", p["ad"])
    spec = dict(id=p["id"], ad=p["ad"], grup=p["grup"], model=p["model"], kwh=round(kwh, 3),
                V=(vm.group(1)+" V") if vm else ("HV" if "High" in p["ad"] else "51,2 V"),
                Ah=(am.group(1)+" Ah") if am else None, hucre=hucre[0] if hucre else "", hucreAdet=hucre[1] if hucre else 0)
    ic.append(spec | dict(malzeme=round(mal, 4), gider=round(mal*rsum, 4), maliyet=round(maliyet, 4),
              gruplar={k: round(v, 4) for k, v in sorted(gr.items(), key=lambda x: -x[1])}, tahmini=tah, eksik=eks))
    bayi.append(spec | dict(b=round(maliyet * (1 + GIZLI_KAR), 4)))
json.dump(dict(surum=surum, oranlar=K["oranlar"], urunler=ic), open(ic_out, "w"), ensure_ascii=False, indent=1)
json.dump(dict(surum=surum, c=1.0, urunler=bayi), open(bayi_out, "w"), ensure_ascii=False, indent=1)
for u in ic: print(f'{u["model"]:22} {u["ad"][:32]:32} {u["kwh"]:7.2f} kWh  mal {u["malzeme"]:9.2f}  maliyet {u["maliyet"]:9.2f}  tah {u["tahmini"]} eks {u["eksik"]}')
