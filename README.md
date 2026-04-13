# 🔬 Skin Disease Classification — HAM10000

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.1%2B-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Dataset](https://img.shields.io/badge/Dataset-HAM10000-orange)](https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000)

A deep learning pipeline for classifying **7 types of skin lesions** from dermoscopic images using the [HAM10000 dataset](https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000) (10,015 images). The project compares **5 CNN architectures** with a two-phase transfer learning strategy and class-balanced training to handle severe data imbalance.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Disease Classes](#disease-classes)
- [Models Compared](#models-compared)
- [Key Techniques](#key-techniques)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [Usage](#usage)
- [Results](#results)
- [License](#license)

---

## Overview

Skin cancer is one of the most common cancers worldwide. Early and accurate detection is critical for patient outcomes. This project builds and benchmarks multiple deep learning models to classify dermoscopic images into 7 diagnostic categories, with a focus on handling the extreme class imbalance present in real-world dermatological datasets.

## 🏥 Disease Classes

| Code    | Disease                  | Description                              |
|---------|--------------------------|------------------------------------------|
| `akiec` | Actinic Keratosis        | Pre-cancerous scaly patches              |
| `bcc`   | Basal Cell Carcinoma     | Most common skin cancer                  |
| `bkl`   | Benign Keratosis         | Non-cancerous skin growths               |
| `df`    | Dermatofibroma           | Benign fibrous skin nodules              |
| `mel`   | Melanoma                 | Most dangerous skin cancer               |
| `nv`    | Melanocytic Nevi         | Common moles (dominant class ~67%)       |
| `vasc`  | Vascular Lesion          | Blood vessel-related skin abnormalities  |

## 🧠 Models Compared

| #  | Model             | Type              | Input Size | Notes                            |
|----|-------------------|-------------------|------------|----------------------------------|
| 1  | ResNet18          | Pretrained (ImageNet) | 224×224 | Lightweight baseline             |
| 2  | AlexNet           | Pretrained (ImageNet) | 224×224 | Classic architecture             |
| 3  | ResNet50          | Pretrained (ImageNet V2) | 224×224 | Deep residual network          |
| 4  | EfficientNet-B0   | Pretrained (ImageNet) | 224×224 | Efficiency-optimized             |
| 5  | EfficientNet-B4   | Pretrained (ImageNet) | 380×380 | **Best model** — highest accuracy|

## 🔧 Key Techniques

- **Two-Phase Fine-Tuning**: Phase 1 trains head only (frozen backbone); Phase 2 unfreezes all layers at a lower LR
- **WeightedRandomSampler**: Oversamples minority classes in each batch
- **Class-Weighted CrossEntropy Loss**: Higher penalty for misclassifying rare diseases
- **Label Smoothing (0.1)**: Prevents overconfident predictions
- **Cosine Annealing LR Scheduler**: Smooth learning rate decay
- **Gradient Clipping**: Prevents exploding gradients (`max_norm=1.0`)
- **Test-Time Augmentation (TTA ×5)**: Averages predictions over 5 augmented views for extra accuracy
- **Strong Data Augmentation**: Random crop, flip, rotation, color jitter, Gaussian blur, random erasing

## 📁 Project Structure

```
skin-disease-classification/
├── .gitignore                         # Excludes dataset & checkpoints
├── README.md                          # This file
├── requirements.txt                   # Python dependencies
├── setup_dataset.py                   # One-click dataset download script
└── skin_disease_classification.ipynb  # Main training notebook
```

## ⚙️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/skin-disease-classification.git
cd skin-disease-classification
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Kaggle API

1. Go to [kaggle.com/settings](https://www.kaggle.com/settings)
2. Click **Create New Token** to download `kaggle.json`
3. Place it in `~/.kaggle/kaggle.json` (Linux/Mac) or `C:\Users\<you>\.kaggle\kaggle.json` (Windows)

### 4. Download the Dataset (~3 GB)

```bash
python setup_dataset.py
```

This will download and extract the HAM10000 dataset into `./ham10000/`.

> **Note**: You must first accept the [dataset rules on Kaggle](https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000) before downloading.

## 🚀 Usage

Open the notebook in **Google Colab** (recommended for GPU access) or **Jupyter Lab**:

```bash
jupyter lab skin_disease_classification.ipynb
```

The notebook will:
1. Load and explore the HAM10000 metadata
2. Create balanced data loaders
3. Train all 5 models with two-phase fine-tuning
4. Evaluate the best model (EfficientNet-B4) with TTA
5. Generate 9 publication-ready graphs saved to `./graphs/`

## 📊 Results

### Visualizations Generated

| #  | Graph                                          |
|----|------------------------------------------------|
| 1  | Validation Accuracy — All 5 Models             |
| 2  | Validation Loss — All 5 Models                 |
| 3  | EfficientNet-B4 Train vs Val Accuracy          |
| 4  | EfficientNet-B4 Train vs Val Loss              |
| 5  | Best Validation Accuracy Bar Chart             |
| 6  | Confusion Matrix (EfficientNet-B4, TTA ×5)     |
| 7  | F1 Score per Disease Class                     |
| 8  | Precision vs Recall per Class                  |
| 9  | Dataset Class Distribution Pie Chart           |

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

**Made with ❤️ for dermatological AI research.**
