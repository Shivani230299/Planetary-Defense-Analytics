# 🪐 Planetary Defense Analytics
### Classifying and Predicting Asteroid Properties

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-orange?logo=scikitlearn)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Model-red)](https://xgboost.ai/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Interactive%20App-FF4B4B?logo=streamlit)](https://streamlit.io/)

## 🌐 Live Application

**[Open Planetary Defense Analytics – Streamlit App](https://planetary-defense-analytics-2gp2365gzu8q6dsjhcyvfe.streamlit.app/)**

## 📌 Project Overview

Planetary Defense Analytics is an end-to-end machine learning project that uses asteroid physical and orbital properties to perform two prediction tasks:

1. **PHA Classification:** Predict whether an asteroid is a Potentially Hazardous Asteroid (PHA) or Non-Potentially Hazardous Asteroid.
2. **Asteroid Diameter Regression:** Predict the diameter of an asteroid based on its physical and orbital characteristics.

I followed a complete machine learning workflow, including data inspection, cleaning, exploratory data analysis, feature engineering, feature selection, model training, evaluation, hyperparameter tuning, and model saving.

The project also includes an interactive Streamlit application where users can enter asteroid parameters and view the predicted PHA classification and asteroid diameter.

## 📊 Dataset Overview

I used separate datasets for the two prediction tasks.

| Task | Number of Records |
|---|---:|
| PHA Classification | 938,599 |
| Asteroid Diameter Regression | 136,209 |

## ⚙️ Project Workflow

### 1. Data Loading, Inspection and Cleaning
- Loaded and inspected the asteroid datasets.
- Examined data types, missing values, duplicate records, and dataset structure.
- Performed the required data cleaning.

### 2. Exploratory Data Analysis (EDA)
- Analyzed feature distributions and relationships.
- Examined numerical and categorical variables.
- Used visualizations to understand the asteroid data and identify useful patterns.

### 3. Feature Engineering and Feature Selection
- Performed feature engineering and selected relevant features for both prediction tasks.
- Prepared separate feature and target datasets.
- Split the datasets into training and testing sets using an 80:20 ratio.

**PHA Classification – 5 selected features**

`e`, `H`, `n`, `a`, `per_y`

I excluded `neo`, `class`, `q`, `moid`, and `moid_ld` to avoid target leakage and retain relevant predictive information.

**Asteroid Diameter Regression – 13 selected features**

`H`, `albedo`, `e`, `a`, `q`, `i`, `om`, `w`, `ma`, `ad`, `n`, `per`, `moid`

### 4. PHA Classification – Model Training and Evaluation

I trained and evaluated three classification models:

- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier

**Class Imbalance Handling**

I used class-weighting techniques to address the class imbalance:

- Logistic Regression: `class_weight='balanced'`
- Random Forest: `class_weight='balanced'`
- XGBoost: `scale_pos_weight`

I used `RandomizedSearchCV` with 5-fold cross-validation and Recall as the scoring metric for hyperparameter tuning.

**Best Performing Model: Tuned Random Forest Classifier**

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 99.57% |
| Precision | 33.63% |
| Recall | 99.52% |
| F1-Score | 50.28% |
| ROC-AUC | 99.82% |

The selected model correctly identified **411 out of 413 hazardous asteroids** in the test set, with 2 false negatives.

I prioritized Recall because identifying as many potentially hazardous asteroids as possible is important for this prediction task.

### 5. Asteroid Diameter Regression – Model Training and Evaluation

I trained and evaluated three regression models:

- Linear Regression
- Random Forest Regressor
- Gradient Boosting Regressor

**Preprocessing**

- Linear Regression: Median Imputation and Standard Scaling.
- Random Forest Regressor: Median Imputation.
- Gradient Boosting Regressor: Median Imputation.

I created a reusable evaluation function to calculate MAE, MSE, RMSE, and R² across the regression models.

I used `RandomizedSearchCV` with 3-fold cross-validation and R² as the scoring metric for hyperparameter tuning.

**Best Performing Model: Tuned Gradient Boosting Regressor**

| Evaluation Metric | Score |
|---|---:|
| MAE | 0.4941 |
| MSE | 6.4540 |
| RMSE | 2.5405 |
| R² | 0.9360 |

Although Random Forest achieved a slightly lower MAE, Gradient Boosting performed better in MSE, RMSE, and R². Therefore, I selected the tuned Gradient Boosting Regressor as the final regression model.

### 6. Model Saving

I saved the final trained model pipelines using **Joblib** so that the trained models can be reused by the Streamlit application without retraining.

## 📁 Project Notebooks

The project workflow is organized into the following Jupyter notebooks:

1. `01_PHA_Data_Loding_Inspection_and_Cleaning.ipynb`
2. `02_EDA.ipynb`
3. `03_Feature_Engineering_and_Feature_Selection Albedo.ipynb`
4. `04_PHA_Classification_Model_Training_Evaluation_and_Tuning.ipynb`
5. `05_Asteroid_Diameter_Regression_Model_Training_Evaluation_and_Tuning.ipynb`

## 🛠️ Technologies and Libraries

- **Programming Language:** Python
- **Data Manipulation:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn, XGBoost
- **Model Persistence:** Joblib
- **Interactive Application:** Streamlit
- **Development Environment:** Jupyter Notebook, VS Code

## 👩‍💻 Author

**Shivani**

## 🔗 Project Repository

[Planetary Defense Analytics – GitHub Repository](https://github.com/Shivani230299/Planetary-Defense-Analytics)

---

*An end-to-end machine learning project for asteroid hazard classification and diameter prediction.*
