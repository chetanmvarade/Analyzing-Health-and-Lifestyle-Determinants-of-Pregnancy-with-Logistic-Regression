#  **Project: Analyzing Health and Lifestyle Determinants of Pregnancy with Logistic Regression**

---

#  1. **Introduction**

Maternal health is a major public health concern, especially in developing regions where pregnancy-related complications such as abortion, stillbirth, neonatal deaths, and low birth weight are common. Early identification of health and lifestyle risk factors through **pre-conception care** can greatly reduce the likelihood of adverse pregnancy outcomes.

This project examines how demographic, health, lifestyle, nutritional, and reproductive factors influence pregnancy success and adverse pregnancy outcomes among women in **Nashik district, Maharashtra**, using **Logistic Regression**, a powerful statistical modeling method for binary outcomes.

The study is based on detailed field data collected through structured enrollment forms filled by health workers under a pre-conception care program.

---

#  2. **Objectives of the Study**

### ✔ Primary Objective

To analyze how different maternal and lifestyle factors influence pregnancy outcomes using logistic regression.

### ✔ Specific Objectives

* Identify significant maternal predictors such as **age, BMI, education, family type, and occupation**.
* Evaluate the role of lifestyle habits including **tobacco, smoking, and alcohol use**.
* Assess nutritional indicators (**calorie intake**, **protein intake**) and reproductive history (**previous adverse outcomes**, parity).
* Model adverse pregnancy outcomes:
    ✓ Abortion
    ✓ Stillbirth
    ✓ Low Birth Weight (LBW)
    ✓ Early Neonatal Death
    ✓ Pregnancy status (till Jan 2019)

---

#  3. **Data Collection Procedure**

Data was collected from rural and semi-urban women in Nashik district through PHCs and sub-centers.

### The dataset includes:

#### **Demographic Factors**

  * Age
  * Caste
  * Family Type
  * Education
  * Occupation
  * Age at marriage

#### **Health & Anthropometric Measures**

  * BMI
  * Height
  * Weight

#### **Lifestyle Indicators**

  * Tobacco consumption
  * Smoking
  * Alcohol intake

#### **Nutritional Indicators**

  * Calorie intake (%)
  * Protein intake (%)

#### **Reproductive History**

  * Parity
  * Previous adverse pregnancy outcome
  * Pregnancy status (till January 2019)

Data was later digitized and cleaned for analysis.

---

#  4. **Data Preprocessing & Cleaning**

* Missing values were imputed using **mode** for categorical variables.
* Outcome variables were coded as binary (0 = No, 1 = Yes).
* Predictors were converted into binary/ordinal variables:

    * Age < 20
    * BMI < 18.5 (Underweight)
    * BMI > 25 (Overweight)
    * Calorie intake < 50%
    * Protein intake < 50%
* Outliers were noted in nutritional data.
* Multicollinearity was checked in multivariate models.

---

#  5. **Methodology**

### The core statistical method used is:

# **Logistic Regression**

Used to model binary outcomes such as:

    * Pregnant / Not Pregnant
    * Abortion / No Abortion
    * Stillbirth / No Stillbirth
    * LBW / Normal weight
    * Neonatal death / No death

It estimates **log-odds**, which are converted into **Odds Ratios (OR)** for interpretation.

### ✔ Logistic Regression Equation

log(p) = β0 ​+ β1_​X1 ​+ β2_​X2​ + …

### ✔ Odds Ratio Interpretation

    * OR = 1 → No effect
    * OR > 1 → Increased risk
    * OR < 1 → Protective effect

---

#  6. **Univariate Logistic Regression Results (One Predictor at a Time)**

Each predictor was tested individually for each outcome.

Below is a summary of key findings:

---

#  **Outcome 1: Abortion**

### **Significant Predictors**

  * **Low BMI (<18.5): OR ≈ 1.23**
  * **Low education (<10th): OR ≈ 1.15**
  * **Multiparity: OR ≈ 1.42**
  * **Family Type (Joint families slightly protective)**

### **Interpretation**

Women with poor nutrition (low BMI) or low education are more likely to experience abortion. Multiple pregnancies increase physical stress, increasing risk.

---

#  **Outcome 2: Stillbirth**

### **Significant Predictors**

  * **Age < 20 years: OR ≈ 2.04 (very high risk)**
  * **Low calorie intake: OR ≈ 1.16**

### **Interpretation**

Young mothers (<20) have twice the risk of stillbirth. Poor nutrition also increases risk due to insufficient fetal support.

---

#  **Outcome 3: Low Birth Weight (LBW)**

### **Significant Predictors**

  * **Protein intake <50%: OR ≈ 3.35 (extremely high risk)**
  * **Previous adverse outcome: OR ≈ 2.71**
  * **Calorie intake <50% also shows high OR**

### **Interpretation**

LBW strongly correlates with malnutrition. Lack of dietary protein and calories significantly reduces fetal growth.

---

#  **Outcome 4: Early Neonatal Death**

### **Significant Predictors**

  * **Tobacco/Smoking/Alcohol use: OR ≈ 1.38**
  * **Low maternal nutrition**
  * **Multiparity (unstable OR due to data imbalance)**

### **Interpretation**

Unhealthy habits and poor maternal diet increase risk of neonatal death.

---

#  **Outcome 5: Pregnancy Till January 2019**

### **Significant Predictors**

From Python output:

| Predictor                | Coefficient | Interpretation                                  |
| ------------------------ | ----------- | ----------------------------------------------- |
| Age < 20                 | -0.479      | Lower pregnancy likelihood                      |
| BMI > 25                 | +0.461      | Higher pregnancy likelihood                     |
| Occupation               | +0.208      | Working women more likely to be pregnant        |
| Previous adverse outcome | +0.863      | Higher monitoring increases pregnancy reporting |
| Low calorie intake       | -0.408      | Nutrition deficiency lowers pregnancy rate      |
| Low protein intake       | -0.640      | Poor nutrition reduces fertility                |

### **Interpretation**

Optimal BMI and employment status favor pregnancy, while very young age and poor nutrition reduce fertility.

---

#  7. **Visualization Results**

### 📊 **Histograms**

  * Most pregnant women are aged **20–25 years**
  * Most pregnant women have **normal BMI (18–24)**
  * Nutrition levels are low (<70% requirement) even among pregnant women

###  **Boxplots**

  * Pregnant women show **stable BMI and calorie/protein intake**
  * Non-pregnant women show greater variability in nutrition and BMI

---

#  8. **Discussion of Findings**

### Key insights:

  * **Maternal nutrition (calories & protein)** is one of the strongest predictors of adverse pregnancy outcomes.
  * **Young age (<20)** increases risk of stillbirth and pregnancy complications.
  * **Low education** reduces pregnancy preparedness.
  * **Tobacco, smoking, and alcohol** significantly contribute to early neonatal death.
  * **Multiparity** increases risk of abortion and low birth weight.
  * Women with previous adverse outcomes are more closely monitored, hence report more pregnancies.

The results align with global research emphasizing **nutrition**, **maternal age**, and **education** as major determinants of pregnancy health.

---

#  9. **Strengths of the Project**

  * Real field data from Nashik district
  * Rich dataset covering demographic, nutritional, and lifestyle variables
  * Analysis at both univariate and multivariate levels
  * Use of both **Python** and **R**
  * Public health relevance
  * Strong practical implications for pre-conception care programs

---

#  10. **Limitations**

  * Cross-sectional data → No cause-effect conclusions
  * Some self-reported variables (e.g., alcohol) may have bias
  * Extreme odds ratios indicate possible data imbalance
  * Mental health indicators were not included

---

#  11. **Conclusion**

The study successfully identifies major determinants influencing pregnancy outcomes. The strongest predictors of adverse outcomes include:

  * **Poor maternal nutrition (protein & calorie deficit)**
  * **Young maternal age (<20 years)**
  * **Low BMI (<18.5)**
  * **Multiple pregnancies (parity)**
  * **Unhealthy lifestyle behaviors (tobacco, smoking, alcohol)**
  * **Previous pregnancy complications**

Positive predictors of pregnancy include:

  * **Higher BMI**
  * **Better education**
  * **Employment**
  * **Nuclear family structure**

These results highlight the need for:

  * Strengthening **pre-conception care**
  * Improving **maternal nutrition programs**
  * Enhancing **health literacy**
  * Reducing **early marriages**
  * Counseling women on lifestyle risk factors
