<p align="center">
  <img src="assets/banner.svg" alt="Explainable Skin Lesion Analysis" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-in%20progress-E07A5F?style=flat-square" alt="Status: in progress">
  <img src="https://img.shields.io/badge/PyTorch-Python-1F4E5F?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch and Python">
  <img src="https://img.shields.io/badge/dataset-HAM10000-3D8D8A?style=flat-square" alt="Dataset: HAM10000">
  <img src="https://img.shields.io/badge/use-research%20only-6B7280?style=flat-square" alt="Research use only">
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#how-it-works">How it works</a> •
  <a href="#dataset">Dataset</a> •
  <a href="#results">Results</a> •
  <a href="#repository-structure">Structure</a> •
  <a href="#roadmap">Roadmap</a> •
  <a href="#türkçe-özet">Türkçe</a>
</p>

## Overview

A model that only says *"melanoma, 91%"* is hard for a doctor to trust. This project looks at the questions that come next:

| Question | Approach | Status |
|---|---|:---:|
| **What** is this lesion? | Deep learning classification into 7 lesion types | ✅ Trained |
| **Why** did the model decide that? | Grad-CAM++ heatmaps over the original image | ⏳ Next |
| **How sure** is the model? | Calibration (ECE, temperature scaling) and MC dropout | 🔧 Code ready |
| **How can a person read it?** | A short report supported by a language model | 📝 Planned |

**Research question:** On a public dermoscopy dataset, how do CNN and Transformer models compare in accuracy, explainability and calibration?

This is my graduation thesis in Computer Engineering at Dumlupınar University, Turkey.

## How it works

<p align="center">
  <img src="assets/pipeline.svg" alt="Pipeline: dermoscopic image, classifier, then Grad-CAM++ and uncertainty, then report" width="100%">
</p>

1. **Classify.** A dermoscopic image is assigned to one of seven lesion types.
2. **Explain.** Grad-CAM++ highlights the regions that influenced the decision most.
3. **Measure confidence.** Uncertain predictions can be flagged for a closer look.
4. **Report.** The outputs are combined into a short, readable summary.

<p align="center"><em>Target pipeline. See the status column above for what is finished.</em></p>

## Dataset

The project uses [HAM10000](https://doi.org/10.7910/DVN/DBW86T), a public collection of 10,015 dermoscopic images.

<p align="center">
  <img src="assets/class_distribution.svg" alt="HAM10000 class distribution, from 6,705 melanocytic nevi to 115 dermatofibromas" width="100%">
</p>

About two thirds of the images belong to a single class. A model could reach roughly 67% accuracy by always predicting "nevus", so accuracy alone is misleading here. Balanced accuracy and per-class recall matter more, especially for melanoma.

### Splitting without leakage

HAM10000 often has several photos of the same lesion. A random split would put them in both training and evaluation sets and inflate the results. Here, all images of a lesion stay in the same set.

| Set | Images |
|---|:---:|
| Training | 7,182 |
| Validation | 1,418 |
| Test | 1,415 |

The exact splits are in [`bolme/`](bolme).

> The images are not included in this repository. Please download them from the original source.

## Results

<p align="center">
  <img src="assets/results.svg" alt="Balanced accuracy and melanoma recall for five trained models" width="100%">
</p>

| Model | Loss | Accuracy | Balanced accuracy | Macro AUROC | Melanoma recall | Nevi flagged as melanoma |
|---|---|:---:|:---:|:---:|:---:|:---:|
| ResNet50 | Unweighted | **81.9%** | 67.4% | **0.966** | 61.1% | 62 |
| ResNet50 | Focal | 81.7% | 71.8% | 0.955 | 49.7% | **58** |
| ResNet50 | Class-weighted | 69.0% | 74.7% | 0.942 | **65.6%** | 196 |
| EfficientNet-B0 | Class-weighted | 78.5% | 77.8% | 0.955 | 63.7% | 104 |
| ViT-B/16 | Class-weighted | 81.0% | **79.1%** | 0.960 | 59.9% | 65 |

*Preliminary results on the validation set, from a single seed. The test set is kept for the final evaluation.*

**What I learned so far**

- **No model wins everywhere.** ViT-B/16 has the best balanced accuracy, but class-weighted ResNet50 catches more melanomas.
- **Class weights have a price.** On ResNet50 they raised melanoma recall from 61% to 66%, but false melanoma alarms went from 62 to 196.
- **Balanced accuracy can hide a risk.** Focal loss improved it while melanoma recall fell to 50%, so I report melanoma separately.
- **Smaller can be better.** EfficientNet-B0 has about 4 million parameters against ResNet50's 23.5 million, and beat it on accuracy, balanced accuracy and AUROC with the same loss.

<details>
<summary><b>Confusion matrix: EfficientNet-B0</b></summary>

<p align="center">
  <img src="results/efficientnet_b0_agirlikli/karisiklik_matrisi.png" alt="EfficientNet-B0 confusion matrix on the validation set" width="70%">
</p>

Rows are true classes, columns are predictions.

</details>

## Repository structure

| Folder | Content |
|---|---|
| [`notebooks/`](notebooks) | Step-by-step notebooks, from data exploration to ViT training |
| [`src/`](src) | Data splitting, calibration and uncertainty code |
| [`bolme/`](bolme) | Training, validation and test splits |
| [`results/`](results) | Metrics, training histories and confusion matrices |
| [`notlar/`](notlar) | Research diary (in Turkish) |

Install the dependencies with `pip install -r requirements.txt`. The notebooks were run on cloud GPUs and expect HAM10000 to be downloaded separately.

## Roadmap

- [x] Data exploration and class imbalance analysis
- [x] Lesion-based data split with leakage checks
- [x] CNN models: ResNet50 and EfficientNet-B0
- [x] Loss function comparison
- [x] Transformer model: ViT-B/16
- [ ] Repeat experiments with more seeds
- [ ] Grad-CAM++ explanations and error analysis
- [ ] Calibration and uncertainty results
- [ ] Language model supported report
- [ ] Final test set evaluation

## Disclaimer

This is a research project, not a medical device. It must not be used for diagnosis. Please see a dermatologist about any skin concern.

## Türkçe özet

Bu proje, Dumlupınar Üniversitesi Bilgisayar Mühendisliği bitirme tezimdir. HAM10000 veri setinde CNN ve Transformer modellerini doğruluk, açıklanabilirlik ve kalibrasyon açısından karşılaştırıyorum. Şu ana kadar ResNet50, EfficientNet-B0 ve ViT-B/16 eğitildi. Doğrulama setinde en yüksek dengeli doğruluğa %79,1 ile ViT-B/16, en yüksek melanom duyarlılığına %65,6 ile ağırlıklı ResNet50 ulaştı. Sıradaki adımlar Grad-CAM++ ve kalibrasyon. Tanı amacıyla kullanılamaz.

## Reference

Tschandl, P., Rosendahl, C. & Kittler, H. *The HAM10000 dataset, a large collection of multi-source dermatoscopic images of common pigmented skin lesions.* Scientific Data 5, 180161 (2018). [doi:10.1038/sdata.2018.161](https://doi.org/10.1038/sdata.2018.161)

## Contact

**Safiye Alaca**, final-year Computer Engineering student

[LinkedIn](https://www.linkedin.com/in/safiyealaca/) • [GitHub](https://github.com/Safiye-alaca)
