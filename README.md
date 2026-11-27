# Dermoskopik Cilt Lezyonu Analizinde Açıklanabilir ve Güvenilir Yapay Zeka

Bitirme tezi · Safiye Alaca · Bilgisayar Mühendisliği, Dumlupınar Üniversitesi

**Araştırma sorusu:** Açık bir dermoskopi veri setinde (HAM10000) CNN ve Transformer tabanlı modeller
doğruluk, açıklanabilirlik ve kalibrasyon açısından nasıl karşılaştırılır?

> Araştırma prototipidir, klinik karar verici değildir.

## Klasör yapısı

| Klasör | İçerik |
| --- | --- |
| `notebooks/` | Colab notebook'ları (gün gün) |
| `src/` | Tekrar kullanılan kod: veri bölme, metrikler, kalibrasyon |
| `results/` | Tablolar ve şekiller |
| `notlar/` | Günlük notlar, okuma özetleri |

Veri (`data/`) ve model ağırlıkları GitHub'a yüklenmez; veri Google Drive'da tutulur.

## Veri

HAM10000 — Tschandl, Rosendahl ve Kittler (2018), *Scientific Data* 5, 180161.
Kaggle: `kmader/skin-cancer-mnist-ham10000`

## İlerleme

- [ ] Hafta 1: Kurulum, EDA, lezyon bazlı bölme, DataLoader, ilk eğitim
- [ ] Hafta 2: Baseline (ResNet50, EfficientNet-B0), metrikler
- [ ] Hafta 3: Transformer (ViT-B/16, Swin-T), 3 seed
- [ ] Hafta 4: Grad-CAM / Grad-CAM++, hata analizi
- [ ] Hafta 5: Kalibrasyon, temperature scaling
- [ ] Hafta 6: Yazım
