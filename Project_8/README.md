
# 🩺 Heart Disease Data Analysis

## 📘 Overview
This project performs an exploratory data analysis (EDA) on the **Heart 2020 Cleaned Dataset**, aiming to understand key factors associated with **heart disease**.  
The analysis focuses on demographic, behavioral, and health-related features such as smoking, alcohol consumption, gender, race, and diabetes.

---

## 🧰 Steps Performed
1. **Data Loading & Cleaning**
   - Imported necessary libraries (`numpy`, `pandas`, `matplotlib`, `seaborn`).
   - Loaded the dataset and removed all rows containing null values using `dropna()`.
   - Verified data structure, unique values, and data types.

2. **Feature Analysis**
   - Explored relationships between **HeartDisease** and factors like:
     - `AlcoholDrinking`
     - `Smoking`
     - `Sex`
     - `Race`
     - `GenHealth`
     - `Diabetic`
     - `AgeCategory`, `Asthma`, `KidneyDisease`, and `SkinCancer`.

3. **Visualization**
   - Used **Seaborn count plots** to visualize distributions and compare different groups across health-related categories.

---

## 📊 Key Insights

### 1. Heart Disease Prevalence
- A large portion of participants **do not have heart disease**.
- The number of heart disease patients is **significantly smaller**, indicating that heart disease cases are less common in the dataset.

### 2. Smoking Behavior
- There are **more non-smokers than smokers**.
- Despite this, a notable number of smokers exist, suggesting that smoking remains a relevant risk behavior worth monitoring.

### 3. Alcohol Consumption
- The majority of individuals are **non-alcohol drinkers**.
- This implies that alcohol consumption may not be a dominant lifestyle factor among the surveyed population.

### 4. Gender Distribution
- The dataset shows **slightly more females** than males.
- This indicates balanced representation, allowing gender-based heart disease analysis.

### 5. Race Distribution
- The **White** group dominates the dataset, followed by **Hispanic** and **Black** populations.
- Minority racial groups (Asian, American Indian/Alaskan Native) have smaller representation.

### 6. General Health Perception
- Most respondents rate their health as **“Very Good”** or **“Good.”**
- A smaller portion reported **“Poor”** or **“Fair”** health, which may correlate with heart disease prevalence.

### 7. Diabetes
- A large majority of individuals **do not have diabetes**.
- However, a smaller but significant portion does, indicating a possible connection between **diabetes and heart disease** that deserves deeper exploration.

---

## 🧩 Additional Analysis Performed
- Custom Python functions were written to calculate:
  - Number of alcohol drinkers with heart disease.
  - Number of smokers with heart disease.
  - Heart disease distribution by gender and age category.
  - Correlations between **heart disease**, **kidney disease**, and **skin cancer**.

---

## 📈 Tools & Libraries
- **Python 3**
- **NumPy**
- **Pandas**
- **Matplotlib**
- **Seaborn**

---

## 🩸 Conclusion
The analysis highlights several behavioral and demographic patterns associated with heart disease.  
Most participants report good health, are non-smokers, and do not consume alcohol.  
Future steps could include:
- Building predictive models for heart disease risk.
- Performing correlation and regression analysis to identify the most influential factors.
