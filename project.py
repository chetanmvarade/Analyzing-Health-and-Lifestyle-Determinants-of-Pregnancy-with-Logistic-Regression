import pandas as pd
import statsmodels.api as sm
from sklearn.impute import SimpleImputer

# Load the dataset
df = pd.read_csv("D:/pythonProject/Data_for_Project.csv")

# Target variable is Abortion
target = 'Abortion'

# Predictor variables
predictors = ['Age_Less_Than_20', 'BMI_Less_Than_185', 'Caste_cat', 'Familytype', 'Education_Cat_New',
    'Occupation_Cat', 'Consanguinity', 'Multi_Parity', 'Adverse_Outcome_Privious',
    'Caloriy_Intake_Less_Than_50_Perc', 'Protein_Intake_Less_Than_50_Perc']

# Drop rows where target is missing
df = df[df[target].notnull()]

# Impute missing values with mode
imputer = SimpleImputer(strategy='most_frequent')
df_imputed = pd.DataFrame(imputer.fit_transform(df[[target] + predictors]), columns=[target] + predictors)

# Convert target column to int
df_imputed[target] = df_imputed[target].astype(int)

# Loop over each predictor and run separate logistic regression
for predictor in predictors:
    X = df_imputed[[predictor]]
    y = df_imputed[target]

    # Add constant (intercept)
    X_const = sm.add_constant(X)

    # Fit logistic regression model
    model = sm.Logit(y, X_const)
    result = model.fit(disp=False)  # disp=False suppresses output during fitting

    # Extract and print the coefficient summary for this predictor
    print(f"\nLogistic Regression Summary: Abortion ~ {predictor}")
    print(result.summary2())
    # Extract intercept and coefficient
    intercept = result.params['const']
    coefficient = result.params[predictor]

    # Print the values
    print(f"\nLogistic Regression Coefficients: Abortion ~ {predictor}")
    print(f"Intercept (const): {intercept:.4f}")
    print(f"Coefficient ({predictor}): {coefficient:.4f}")

print('#####################################################################################################')

# Load the dataset
df = pd.read_csv("D:/pythonProject/Data_for_Project.csv")

# Target variable Still Birth
target = 'Still_Birth'

# Predictor variables
predictors = [
    'Age_Less_Than_20', 'BMI_Less_Than_185', 'Caste_cat', 'Familytype', 'Education_Cat_New',
    'Occupation_Cat', 'Consanguinity', 'Multi_Parity', 'Adverse_Outcome_Privious',
    'Caloriy_Intake_Less_Than_50_Perc', 'Protein_Intake_Less_Than_50_Perc'
]

# Replace missing values in target with 1
df[target] = df[target].fillna(1)

# Impute missing values in predictors using most frequent value (mode)
imputer = SimpleImputer(strategy='most_frequent')
df_imputed = pd.DataFrame(imputer.fit_transform(df[[target] + predictors]), columns=[target] + predictors)

# Convert target column to int
df_imputed[target] = df_imputed[target].astype(int)

# Loop through each predictor variable and fit individual logistic regression
for predictor in predictors:
    X = df_imputed[[predictor]]
    y = df_imputed[target]

    # Add intercept
    X_const = sm.add_constant(X)

    # Fit the logistic regression model
    model = sm.Logit(y, X_const)
    result = model.fit(disp=False)

    # Print summary
    print(f"\nLogistic Regression Summary: Still_Birth ~ {predictor}")
    print(result.summary2())

print('##################################################################################################')

# Load the dataset
df = pd.read_csv("D:/pythonProject/Data_for_Project.csv")

# Target variable is Pregenent_Till_January_2019
target = 'Pregenent_Till_January_2019'

''' You can change the another vatiable Low Birth Weight, Early Neonatal Death:, '''

# Predictor variables
predictors = ['Age_Less_Than_20', 'BMI_Less_Than_185', 'BMI_More_Than_25', 'Caste_cat', 'Familytype', 'Education_Cat_New',
    'Occupation_Cat', 'Consanguinity', 'Multi_Parity', 'Adverse_Outcome_Privious',
    'Caloriy_Intake_Less_Than_50_Perc', 'Protein_Intake_Less_Than_50_Perc', 'Tobacco_or_Smoking_or_alcohol']

# Drop rows where target is missing
# df = df[df[target].notnull()]
df[target] = df[target].fillna(0)
# Impute missing values with mode
imputer = SimpleImputer(strategy='most_frequent')
df_imputed = pd.DataFrame(imputer.fit_transform(df[[target] + predictors]), columns=[target] + predictors)

# Convert target column to int
df_imputed[target] = df_imputed[target].astype(int)

# Loop over each predictor and run separate logistic regression
for predictor in predictors:
    X = df_imputed[[predictor]]
    y = df_imputed[target]

    # Add constant (intercept)
    X_const = sm.add_constant(X)

    # Fit logistic regression model
    model = sm.Logit(y, X_const)
    result = model.fit(disp=False)  # disp=False suppresses output during fitting

    # Extract and print the coefficient summary for this predictor
    #print(f"\nLogistic Regression Summary: Abortion ~ {predictor}")
    #print(result.summary2())


    # Extract intercept and coefficient
    intercept = result.params['const']
    coefficient = result.params[predictor]

    # Print the values
    print(f"\nLogistic Regression Coefficients: Pregnancy Till January 2019  ~ {predictor}")
    print(f"Intercept (const): {intercept:.4f}")
    print(f"Coefficient ({predictor}): {coefficient:.4f}\n")

##########################################################################################################

import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("D:/pythonProject/Data_for_Project.csv")

# Convert target variable to string (if binary)
df['Pregenent_Till_January_2019'] = df['Pregenent_Till_January_2019'].astype(str)

# Variables to plot
variables = [
    'Ageyrsmnth', 'BMI', 'Caloriy_Percentage',
    'Protein_Percentage']

# Set up grid layout for plots
fig, axes = plt.subplots(nrows=3, ncols=2, figsize=(14, 12))
axes = axes.flatten()

# Create boxplots
for i, var in enumerate(variables):
    if var in df.columns:
        sns.boxplot(x='Pregenent_Till_January_2019', y=var, data=df, ax=axes[i])
        axes[i].set_title(f'{var} by Pregnancy Status')
    else:
        axes[i].text(0.5, 0.5, f"'{var}' not found", fontsize=12,
                     ha='center', va='center')
        axes[i].set_title(f'{var} - Missing')

# Hide extra subplot if needed
if len(variables) < len(axes):
    for j in range(len(variables), len(axes)):
        fig.delaxes(axes[j])

plt.tight_layout()
plt.show()

