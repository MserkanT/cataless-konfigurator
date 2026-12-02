# CATALESS Ürün Konfigüratörü (iPad / iPhone / tarayıcı uygulaması)

Seçmeli lityum batarya paketi oluşturma: hücre, seri/paralel, kasa, BMS, reçete ortalamaları → maliyet ve satış fiyatı.

## Nasıl çalışır
- Uygulama GitHub Pages üzerinden yayınlanır; iPad'de Safari → Paylaş → **Ana Ekrana Ekle** ile tam ekran uygulama olur.
- Tüm fiyatlar **tek dosyadan** gelir: `data/parametreler.json`.
- Bu dosya güncellenip `main`'e gönderildiğinde (≈1 dk içinde yayında) tüm cihazlar uygulama açıldığında ya da öne geldiğinde yeni fiyatları kendiliğinden çeker. Başlıktaki **Güncelle** düğmesi elle kontrol eder.
- İnternet yokken son çekilen fiyatlarla çalışır.
- Kayıtlı ürünler her cihazın kendi hafızasında tutulur.

## Fiyat güncelleme
`data/parametreler.json` içinde:
- `surum` → her güncellemede artır (ör. `2026-12-15.1`); cihazlarda "Yeni fiyatlar yüklendi" bildirimi bununla çıkar.
- `hucreler[].fiyat` → hücre alış fiyatı (USD/adet), `durum`: `kesin` / `tahmini`
- `aileler.<AİLE>.*` → reçete ortalamaları (kasa $/kWh, BMS $/paket, modül $/hücre, bara $/kWh, diğerleri $/paket)
- `oranlar` → işçilik, genel gider, amortisman, garanti, finans (malzemenin oranı)
