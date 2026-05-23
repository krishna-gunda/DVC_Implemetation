# DVC_Implementation

A beginner-friendly Machine Learning Pipeline project using **DVC (Data Version Control)**, **Git**, and **Python** for Twitter Sentiment Analysis.

This project was created to understand:

- MLOps basics
- DVC pipelines
- Data versioning
- Git & GitHub workflow
- ML pipeline automation
- Text preprocessing
- Feature engineering
- Model training & evaluation

---

# Project Overview

This project performs:

1. Data Ingestion
2. Data Preprocessing
3. Feature Engineering
4. Model Building
5. Model Evaluation

The dataset used is a Twitter emotion/sentiment dataset.

---

# Technologies Used

- Python
- DVC
- Git
- GitHub
- Scikit-learn
- Pandas
- NumPy
- NLTK

---

# Project Structure

```bash
DVC_Implementation/
│
├── .dvc/
├── data/
│   ├── raw/
│   ├── processed/
│   └── features/
│
├── notebook/
│
├── project_pipeline/
│   ├── data_ingestion.py
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── model_building.py
│   └── model_evaluation.py
│
├── .dvcignore
├── .gitignore
├── dvc.yaml
├── dvc.lock
├── requirements.txt
└── README.md
```

---

# What is DVC?

DVC (Data Version Control) is an MLOps tool used to:

- Track datasets
- Track ML models
- Create ML pipelines
- Automate workflows
- Reproduce experiments

DVC works together with Git.

---

# Beginner Understanding of DVC

Git tracks:

- Python code
- YAML files
- small files

DVC tracks:

- datasets
- large ML models
- pipeline outputs

---

# ML Pipeline Stages

## 1. Data Ingestion

- Downloads dataset
- Loads CSV file
- Splits train/test data
- Saves data inside:

```bash
data/raw/
```

---

## 2. Data Preprocessing

Text cleaning steps:

- Convert to lowercase
- Remove stopwords
- Remove punctuation
- Remove URLs
- Remove numbers
- Lemmatization

Processed files saved inside:

```bash
data/processed/
```

---

## 3. Feature Engineering

Used:

```python
CountVectorizer
```

to convert text into numerical vectors.

Feature files saved inside:

```bash
data/features/
```

---

## 4. Model Building

Machine Learning model trained using processed feature data.

Model saved as:

```bash
model.pkl
```

---

## 5. Model Evaluation

Evaluation metrics used:

- Accuracy
- Precision
- Recall
- ROC-AUC Score

Metrics stored in:

```bash
metrics.json
```

---

# DVC Pipeline

The pipeline is defined inside:

```bash
dvc.yaml
```

Example:

```yaml
stages:
  data_ingestion:
    cmd: python project_pipeline/data_ingestion.py

    deps:
      - project_pipeline/data_ingestion.py

    outs:
      - data/raw
```

---

# Understanding dvc.yaml

| Keyword | Meaning |
|---|---|
| stages | ML pipeline steps |
| cmd | Command to execute |
| deps | Dependencies |
| outs | Output folders/files |

---

# Virtual Environment Setup

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Virtual Environment (Windows)

```bash
venv\Scripts\activate
```

---

# Install Requirements

```bash
pip install -r requirements.txt
```

---

# Important Git Commands Learned

## Initialize Git

```bash
git init
```

---

## Add Files

```bash
git add .
```

---

## Commit Changes

```bash
git commit -m "Initial commit"
```

---

## Connect GitHub Repository

```bash
git remote add origin YOUR_GITHUB_REPO_URL
```

---

## Push to GitHub

```bash
git push -u origin main
```

---

# Important .gitignore

```bash
venv/
__pycache__/
*.pyc
```

Used to ignore:

- virtual environment
- cache files
- temporary files

---

# DVC Commands Learned

## Initialize DVC

```bash
dvc init
```

---

## Run Pipeline

```bash
dvc repro
```

---

## Check Pipeline DAG

```bash
dvc dag
```

---

# NLP Concepts Learned

## Stopwords

Common words removed from text.

Examples:

- the
- is
- and

---

## Lemmatization

Converts words into root/base form.

Example:

```text
running -> run
cars -> car
```

---

## CountVectorizer

Converts text into numerical vectors for ML models.

Example:

```text
"I love AI"
```

becomes numerical values.

---

# Common Errors Solved

## PowerShell Activation Error

Fixed using:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## requirements.txt Installation Error

Wrong:

```bash
pip install requirements.txt
```

Correct:

```bash
pip install -r requirements.txt
```

---

## Git Push Error

Error:

```bash
src refspec main does not match any
```

Solved by:
- making first commit
- checking branch name

---

## DVC YAML Indentation Error

Solved by:
- proper YAML indentation
- correct stage structure

---

# Learning Outcomes

Through this project I learned:

- Basics of MLOps
- DVC workflow
- Git & GitHub
- ML pipeline creation
- NLP preprocessing
- Feature engineering
- Model evaluation
- YAML configuration
- Virtual environments

---

# Future Improvements

- Add Docker
- Add MLflow
- Add CI/CD pipeline
- Deploy model using Flask/FastAPI
- Add cloud storage for DVC remote

---

# Author

Krishna Gunda

AI & ML Student | Data Science Enthusiast | MLOps Beginner

GitHub:
https://github.com/krishna-gunda

---
