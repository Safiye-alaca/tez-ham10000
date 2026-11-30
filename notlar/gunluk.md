# Günlük notlar

Her gün: ne yaptım, kaç saat sürdü, nerede takıldım.

| Tarih | Görev | Süre | Not |
| --- | --- | --- | --- |
| 27.11.2026 | Gün 1: kurulum + meta veri | 2 sa | .gitignore ve gizli dosyalar; veri sızıntısı; sınıf dengesizliği |
| 27.11.2026 | Gün 2 (1. kısım): sınıf ve yaş grafikleri | 1 sa | matplotlib fig/ax, histogram, Drive'a kaydetme |
| 28.11.2026 | Gün 2 (2. kısım): cinsiyet/bölge, sınıf-yaş kutu grafiği, örnek fotoğraflar | 1 sa | subplots, boxplot, groupby, random_state, kısa yol (shortcut) |
| 28.11.2026 | Gün 3: lezyon bazlı bölme | 1 sa | train/val/test, StratifiedGroupKFold, seed araması, sızıntı kontrolü |
| 28.11.2026 | Gün 4: Dataset + DataLoader | 1 sa | piksel/RGB, ToTensor, Normalize, veri artırma, Dataset sınıfı, batch |


## Gün 5 – 30 Kasım 2026: Makale okuma

**ViT (Dosovitskiy vd., 2020):** Görüntü 16×16 parçalara bölünür (224 → 196 parça,
her parça 768 sayı). CNN'deki hazır varsayımlar (yerellik) ViT'de yok, bu yüzden
çok veri ister; ResNet'i ancak ~100 milyon görüntü ölçeğinde geçiyor. Bizde 7.182
eğitim görüntüsü var → önceden eğitilmiş ViT + ince ayar kullanılacak.

**Grad-CAM (Selvaraju vd., 2017):** Son evrişim katmanındaki haritalar, sınıfa göre
gradyanla ağırlıklandırılıp ısı haritası üretiliyor. Kullanım: modelin lezyona mı,
cetvel/kıl/siyah köşe gibi kısayollara mı baktığını kontrol etmek.

**Kalibrasyon (Guo vd., 2017):** Modern ağlar aşırı özgüvenli. ECE ve güvenilirlik
diyagramı ile ölçülecek; sıcaklık ölçekleme (tek parametre T) ile düzeltilecek.
T doğrulama setinde ayarlanacak, doğruluk değişmez.
