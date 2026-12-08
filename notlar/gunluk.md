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




  ## Gün 8 – 1 ve 4 Aralık 2026: Değerlendirme ve kayıp fonksiyonu karşılaştırması

**Değerlendirme fonksiyonu:** degerlendirme_raporu() yazıldı. Sınıf bazında
duyarlılık, özgüllük, AUROC; ayrıca doğruluk, dengeli doğruluk, makro AUROC ve
karışıklık matrisi. Kontrol: kayıtlı Gün 6 modeli 0,819 / 0,674 verdi (birebir aynı).
Notebook: notebooks/gun08_degerlendirme.ipynb

**Deney:** Üç kayıp fonksiyonu, ResNet50. Hepsi ImageNet'ten taze başladı,
seed 42, AdamW lr 1e-4. Ağırlıklı ve focal'da: en fazla 15 epoch, sabır 4,
en iyi model dengeli doğruluğa göre.
- Ağırlıksız CrossEntropy (Gün 6, referans)
- Ağırlıklı CrossEntropy: ağırlık = toplam ÷ (7 × sınıf sayısı). 7. epoch'ta durdu, en iyi epoch 3.
- Focal loss (γ = 2, sınıf ağırlığı yok): 9. epoch'ta durdu, en iyi epoch 5.

**Sonuçlar (doğrulama seti):**

| Sınıf | Ağırlıksız | Ağırlıklı | Focal |
|---|:-:|:-:|:-:|
| akiec | %54 | %63 | %65 |
| bcc | %61 | %70 | %80 |
| bkl | %77 | %77 | %75 |
| df | %50 | %86 | %50 |
| **mel** | **%61** | **%66** | **%50** |
| nv | %90 | %68 | %89 |
| vasc | %79 | %95 | %95 |

| | Ağırlıksız | Ağırlıklı | Focal |
|---|:-:|:-:|:-:|
| Doğruluk | %82 | %69 | %82 |
| Dengeli doğruluk | %67 | %75 | %72 |
| Makro AUROC | 0,97 | 0,94 | 0,96 |
| Melanomu "nv" sanma | 31 | 9 | 38 |
| nv'yi "melanom" sanma | 62 | 196 | 58 |

**Bulgular:**
1. Ağırlıksız modelde AUROC yüksek, duyarlılık düşük → model ayırt edebiliyor
   ama kararları nv'ye kayıyor (sınıf dengesizliği).
2. Ağırlıklı kayıp: melanom kaçırma 31 → 9, ama yanlış alarm 62 → 196 ve
   doğruluk −13 puan. Ağırlıklar fazla sert. AUROC artmadı → yeni bilgi değil,
   karar dengesi değişti.
3. Focal loss: doğruluk korundu, yanlış alarm en az (58), ama melanom duyarlılığı
   %50'ye düştü (en kötü). Olası sebep: mel–nv karışık bölgesinde zor nv'ler
   sayıca çok fazla.
4. Dengeli doğruluk tek başına yanıltıcı: focal'da bcc/vasc/akiec artışı
   melanomdaki düşüşü gizledi. Melanom duyarlılığı ayrıca raporlanacak.
5. Ağırlıklar nadirliğe göre verildi, tehlikeye göre değil → tartışmada yazılacak.

**Karar:** Sonraki modeller ağırlıklı CrossEntropy ile eğitilecek
(melanom duyarlılığı + dengeli doğruluk öncelikli). Yanlış alarm için ileride
yumuşak ağırlık veya eşik ayarı denenebilir.

**Not:** 4 Aralık'ta Colab ilk başta GPU vermedi (cihaz: cpu). "Çalışma zamanının
bağlantısını kes ve sil" ile çözüldü. Eğitim hücresine GPU kontrolü (assert) eklendi.



## Gün 9 – 6 ve 8 Aralık 2026: EfficientNet-B0

**Ne yapıldı:** EfficientNet-B0 (ImageNet) → model.classifier[1] = Linear(1280, 7).
Ağırlıklı CrossEntropy, AdamW lr 1e-4, seed 42, en fazla 15 epoch, sabır 4,
en iyi model dengeli doğruluğa göre. Ortalama epoch süresi 95 sn (ResNet50 ~117 sn).
Notebook: notebooks/gun09_efficientnet.ipynb
Not: İlk denemede Colab bağlantısı 2. epoch'ta koptu; notebook sadeleştirildi
(gereksiz hücreler silindi, "Öncekileri çalıştır" ile hazırlık).

**Sonuç (doğrulama, ikisi de ağırlıklı kayıp):**

| | ResNet50 | EfficientNet-B0 |
|---|:-:|:-:|
| Doğruluk | %69 | %79 |
| Dengeli doğruluk | %75 | %78 |
| Makro AUROC | 0,94 | 0,96 |
| Melanom duyarlılığı | %66 | %64 |
| Melanomu "nv" sanma | 9 | 21 |
| Melanomu iyi huylu sanma (nv+bkl+df+vasc) | 39 | 44 |
| nv'yi "melanom" sanma | 196 | 104 |

**Bulgular:**
1. 6 kat küçük EfficientNet-B0; doğruluk, dengeli doğruluk ve AUROC'ta
   ResNet50'yi geçti, yanlış alarmı yarıya indirdi.
2. En büyük kazanç bcc'de (%70 → %88). df'deki düşüş sadece 1 resim.
3. Melanom duyarlılığı benzer (%66 / %64). "Mel → nv" 9'dan 21'e çıktı, ama
   bütün iyi huylu sınıflara giden melanomlar sayılınca fark küçük (39 / 44).
4. Yeni ölçü: "melanomu iyi huylu sanma" (mel → nv, bkl, df, vasc). Mel → bcc/akiec
   de hata ama hasta yine biyopsiye gider; asıl tehlikeli olan iyi huylu sanmak.
5. Hipotez: az veride küçük model daha az ezberliyor. Tek seed → 3. haftada
   ek seed'lerle doğrulanacak.
