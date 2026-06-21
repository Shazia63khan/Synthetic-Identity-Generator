# Synthetic Identity Generator

## Overview

The Synthetic Identity Generator is a machine learning project that creates high-quality synthetic datasets while preserving the statistical characteristics of the original data. This helps address challenges related to data privacy, security, and limited data availability.

This project uses Gaussian Mixture Models (GMM) from Scikit-learn to learn the distribution of real-world data and generate synthetic samples that closely resemble the original dataset.

---

## Objectives

- Generate synthetic data from real datasets.
- Preserve statistical properties of the original data.
- Validate the similarity between real and synthetic datasets.
- Demonstrate a practical Generative AI application for data privacy and testing environments.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- SciPy
- Matplotlib

---

## Project Structure

```text
Synthetic-Identity-Generator/
│
├── data/
│   └── iris.csv
│
├── src/
│   ├── data_loader.py
│   ├── synthetic_generator.py
│   ├── validator.py
│   ├── visualizer.py
│   └── main.py
│
├── synthetic_data.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Methodology

### 1. Data Loading

The Iris dataset is loaded and prepared for processing.

### 2. Model Training

A Gaussian Mixture Model (GMM) is trained on the original dataset to learn its statistical distribution.

### 3. Synthetic Data Generation

The trained GMM generates new synthetic records that mimic the characteristics of the original data.

### 4. Validation

The Kolmogorov-Smirnov (KS) Test is used to compare the distributions of real and synthetic datasets.

---

## Validation Results

| Feature | KS Statistic |
|----------|-------------|
| Sepal Length | 0.0600 |
| Sepal Width | 0.0933 |
| Petal Length | 0.0667 |
| Petal Width | 0.1333 |

Lower KS Statistic values indicate higher similarity between real and synthetic data.

---

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Project

```bash
python src/main.py
```

---

## Output

The project generates:

- Synthetic dataset (`synthetic_data.csv`)
- Validation statistics
- Distribution comparison results

---

## Future Improvements

- Support multiple datasets
- Implement Kernel Density Estimation (KDE)
- Add advanced visualization dashboards
- Generate larger synthetic datasets

---

## Author

Shazia Bano