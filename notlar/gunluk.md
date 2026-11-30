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


## Gün 6 – 30 Kasım 2026: ResNet50 ile ilk eğitim

**Ne yapıldı:** ImageNet'te önceden eğitilmiş ResNet50 alındı, son katman
(model.fc) 1000 sınıftan 7 sınıfa değiştirildi. Toplam parametre: 23.522.375.
Notebook: notebooks/gun06_resnet50.ipynb

**Ayarlar:** 10 epoch, batch 32, AdamW, öğrenme hızı 0,0001,
CrossEntropyLoss (ağırlıksız, bilerek), seed 42, Colab T4 GPU.
Bir epoch yaklaşık 2 dakika sürdü (toplam ~20 dk).
Model seçimi: doğrulama kaybı en düşük olan epoch kaydedildi (Drive'da, GitHub'da değil).

**Sonuçlar (doğrulama seti, 1.418 görüntü):**

| Ep | Eğitim kaybı | Doğrulama kaybı | Doğruluk | Dengeli doğ. |
|:-:|:-:|:-:|:-:|:-:|
| 1 | 0,79 | 0,57 | %79 | %56 |
| 2 | 0,50 | 0,47 | %84 | %61 |
| **3 ★** | **0,41** | **0,46** | **%82** | **%67** |
| 4 | 0,33 | 0,48 | %84 | %68 |
| 5 | 0,27 | 0,69 | %78 | %72 |
| 6 | 0,23 | 0,49 | %85 | %68 |
| 7 | 0,21 | 0,50 | %85 | %71 |
| 8 | 0,16 | 0,54 | %83 | %74 |
| 9 | 0,15 | 0,61 | %84 | %65 |
| 10 | 0,14 | 0,53 | %85 | %73 |

★ Kaydedilen model (en düşük doğrulama kaybı).
Karşılaştırma: hep "nv" diyen tembel model → doğruluk %67, dengeli doğruluk %14.
Grafik: results/resnet50/kayip_grafigi.png

**Bulgular:**
1. Model öğrendi: doğruluk %85, tembel modelden çok yüksek.
2. 3. epoch'tan sonra ezber (overfitting) başladı: eğitim kaybı düşmeye
   devam ederken doğrulama kaybı yükseldi.
3. Dengeli doğruluk (~%70) normal doğruluktan (~%85) düşük → az örnekli
   sınıflarda (df, vasc, akiec) zayıf. Bu ağırlıksız referans sonuçtur (baseline).
4. 10. epoch'ta doğruluk arttı ama kayıp da arttı → model aşırı özgüvenli
   (Guo vd., 2017 ile uyumlu).
5. Dengeli doğruluk epoch'tan epoch'a çok dalgalı: doğrulamada df ve vasc
   örnekleri çok az, birkaç görüntü bile sonucu oynatıyor.

**Yapılacaklar:**
- 2. haftada ağırlıklı kayıp denenip bu referansla karşılaştırılacak.
- En iyi modeli doğrulama kaybı yerine dengeli doğruluğa göre seçmek düşünülecek.
- Model listesi netleştirilecek (rapordaki DenseNet121/Swin-T ile plandaki
  ResNet50/EfficientNet-B0/ViT-B/16/Swin-T arasında karar).
