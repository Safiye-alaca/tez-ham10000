<p align="center">
  <img src="assets/banner.svg" alt="Explainable Skin Lesion Analysis" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-in%20progress-E07A5F?style=flat-square" alt="Status: in progress">
  <img src="https://img.shields.io/badge/python-3.x-1F4E5F?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/dataset-HAM10000-3D8D8A?style=flat-square" alt="Dataset: HAM10000">
  <img src="https://img.shields.io/badge/use-research%20only-6B7280?style=flat-square" alt="Research use only">
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#how-it-works">How it works</a> •
  <a href="#dataset">Dataset</a> •
  <a href="#results">Results</a> •
  <a href="#roadmap">Roadmap</a> •
  <a href="#türkçe-özet">Türkçe</a>
</p>

## Overview

A model that only says *"melanoma, 91%"* is hard for a doctor to trust. This project looks at the questions that come next:

| Question | Approach |
|---|---|
| **What** is this lesion? | Deep learning classification into 7 lesion types |
| **Why** did the model decide that? | Grad-CAM++ heatmaps over the original image |
| **How sure** is the model? | Uncertainty estimation for each prediction |
| **How can a person read it?** | A short report supported by a language model |

This is my graduation thesis in Computer Engineering at Dumlupınar University, Turkey.

## How it works

<p align="center">
  <img src="assets/pipeline.svg" alt="Pipeline: dermoscopic image, classifier, then Grad-CAM++ and uncertainty, then report" width="100%">
</p>

1. **Classify.** A dermoscopic image is assigned to one of seven lesion types.
2. **Explain.** Grad-CAM++ highlights the regions that influenced the decision most.
3. **Measure confidence.** Uncertain predictions can be flagged for a closer look.
4. **Report.** The outputs are combined into a short, readable summary.

## Dataset

The project uses [HAM10000](https://doi.org/10.7910/DVN/DBW86T), a public collection of 10,015 dermoscopic images.

<p align="center">
  <img src="assets/class_distribution.svg" alt="HAM10000 class distribution, from 6,705 melanocytic nevi to 115 dermatofibromas" width="100%">
</p>

About two thirds of the images belong to a single class. A model could reach roughly 67% accuracy by always predicting "nevus", so accuracy alone is misleading here. Balanced metrics such as macro F1 and per-class recall matter more, especially for melanoma.

> The images are not included in this repository. Please download them from the original source.

## Results

<!-- DOLDUR: TBD yazan yerlere kendi sonuclarini yaz. Sonuc yoksa oldugu gibi birak. -->

| Model | Accuracy | Macro F1 | Melanoma recall |
|---|:---:|:---:|:---:|
| TBD | TBD | TBD | TBD |

*Experiments are ongoing. Final results will be added after the thesis is submitted.*

<!-- GORSEL EKLE: Grad-CAM++ ciktini assets/gradcam.png adiyla yukle, sonra bu satiri ve asagidaki kapanis satirini sil.
### Grad-CAM++ example

<p align="center">
  <img src="assets/gradcam.png" alt="Original lesion image next to its Grad-CAM++ heatmap" width="80%">
</p>
-->

## Roadmap

<!-- DOLDUR: Bitirdigin adimlarda [ ] yerine [x] yaz. -->

- [ ] Data preparation and class imbalance analysis
- [ ] Classification model
- [ ] Grad-CAM++ explanations
- [ ] Uncertainty estimation
- [ ] Language model supported report
- [ ] Thesis submission

## Disclaimer

This is a research project, not a medical device. It must not be used for diagnosis. Please see a dermatologist about any skin concern.

## Türkçe özet

Bu proje, Dumlupınar Üniversitesi Bilgisayar Mühendisliği bitirme tezimdir. Amaç, cilt lezyonlarını sınıflandırırken modelin **neden** o kararı verdiğini Grad-CAM++ ile göstermek, tahminden **ne kadar emin** olduğunu ölçmek ve sonucu dil modeli destekli, okunabilir bir rapora dönüştürmektir. Çalışma devam etmektedir. Tanı amacıyla kullanılamaz.

## Reference

Tschandl, P., Rosendahl, C. & Kittler, H. *The HAM10000 dataset, a large collection of multi-source dermatoscopic images of common pigmented skin lesions.* Scientific Data 5, 180161 (2018). [doi:10.1038/sdata.2018.161](https://doi.org/10.1038/sdata.2018.161)

## Contact

**Safiye Alaca**, final-year Computer Engineering student

<!-- DOLDUR: LinkedIn ve e-posta adresini yaz. -->
[LinkedIn](https://www.linkedin.com/in/KULLANICI-ADIN) • [E-mail](mailto:E-POSTA-ADRESIN)
