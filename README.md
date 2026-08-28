# 💳 Loan Repayment Predictor

A machine learning-based application that predicts whether a borrower is likely to repay a loan based on financial and credit-related information.

The project combines exploratory data analysis, machine learning model comparison, feature importance analysis, and a graphical user interface (GUI) that allows users to enter borrower information and receive a prediction.

---

📌 Project Overview

Loan repayment prediction can help identify patterns in borrower financial and credit information and support data-driven decision making.

This project uses machine learning to analyze factors such as:

- Age
- Annual income
- Monthly income
- Debt-to-income ratio
- Credit score
- Loan amount
- Interest rate
- Loan term
- Installment
- Number of open accounts
- Total credit limit
- Current balance
- Delinquency history
- Public records
- Number of delinquencies
- Employment status
- Grade and subgrade

The trained model processes these features and generates a loan repayment prediction through a user-friendly GUI.

---

🎯 Objectives

The main objectives of this project are to:

- Perform exploratory data analysis on loan-related data.
- Identify relationships between financial and credit features.
- Train multiple machine learning classification models.
- Compare model performance using evaluation metrics.
- Select the best-performing model for the final application.
- Analyze important features influencing predictions.
- Save the trained model and preprocessing components.
- Develop a graphical user interface for making predictions.

---

🧠 Machine Learning Workflow

The project follows an end-to-end machine learning workflow:

Dataset
   ↓
Data Preparation
   ↓
Exploratory Data Analysis
   ↓
Feature Processing
   ↓
Train Multiple Models
   ↓
Model Evaluation
   ↓
Model Comparison
   ↓
Feature Importance Analysis
   ↓
Select Final Model
   ↓
Save Model & Preprocessing Components
   ↓
GUI Application
   ↓
User Input
   ↓
Loan Repayment Prediction


---
🤖 Models Used

Three classification models were trained and evaluated:

Logistic Regression
Decision Tree
Random Forest
Model Comparison
Model	Accuracy	Weighted F1-Score
Logistic Regression	89%	0.88
Decision Tree	90%	0.89
Random Forest	90%	0.89
Final Model

The Decision Tree classifier was selected as the final model used by the application.

The Decision Tree achieved:

Accuracy: 90%
Weighted Precision: 0.91
Weighted Recall: 0.90
Weighted F1-Score: 0.89

Random Forest also achieved 90% accuracy. The Decision Tree was selected as the final model for the application.

---

📊 Model Evaluation

The models were evaluated using:

Accuracy
Precision
Recall
F1-score
Classification reports

The final Decision Tree model achieved an overall accuracy of 90% on the evaluation dataset.

---

🔍 Feature Importance

Feature importance analysis was performed to understand which variables contributed most to the Decision Tree model's predictions.

The most important features included:

Employment status — Unemployed
Debt-to-income ratio
Credit score
Employment status — Student
Employment status — Retired
Total credit limit
Interest rate
Loan amount
Installment
Grade/Subgrade

The analysis shows that employment status, debt-to-income ratio, and credit score were among the most influential features in the trained model.


---
📈 Exploratory Data Analysis

A correlation heatmap was used to examine relationships between numerical variables and the loan repayment target.


---
🖥️ Graphical User Interface

The project includes a graphical user interface developed using Tkinter.

Users can enter borrower information such as:

Age
Income
Credit score
Debt-to-income ratio
Loan amount
Interest rate
Loan term
Credit information
Delinquency information

The application then uses the trained Decision Tree model to generate a loan repayment prediction.


---

🛠️ Technologies Used
Python
Pandas
NumPy
Scikit-learn
Tkinter
Jupyter Notebook
Pickle
Matplotlib
Seaborn
Git
GitHub

---

📁 Project Structure

Loan_Repayment_predictor/
│
├── data/
│   └── original_dataset.csv
│
├── gui/
│   └── app.py
│
├── models/
│   ├── loan_model.pkl
│   ├── scaler.pkl
│   └── features.pkl
│
├── notebooks/
│   └── loan_Repay.ipynb
│
├── reports/
│   ├── model_comparison.png
│   ├── feature_importance.png
│   └── correlation_heatmap.png
│
├── .gitignore
└── README.md

data/

Contains the dataset used for model development.

gui/

Contains the graphical user interface application.

models/

Contains the trained Decision Tree model and the preprocessing components required for prediction.

notebooks/

Contains the Jupyter Notebook used for data analysis, experimentation, model training, and evaluation.

reports/

Contains visualizations and model evaluation results.


---

💾 Saved Model Components

The trained Decision Tree model is stored in:

models/loan_model.pkl

The preprocessing scaler is stored in:

models/scaler.pkl

The model feature information is stored in:

models/features.pkl

These saved components allow the GUI application to use the trained model and the same preprocessing configuration when making predictions.

---

▶️ How to Run
1. Clone the repository
git clone https://github.com/mehroshmaryam-commits/loan-repayment-predictor.git
2. Navigate to the project
cd loan-repayment-predictor
3. Install the required libraries
pip install pandas numpy scikit-learn matplotlib seaborn
4. Run the application
python gui/app.py

The Loan Repayment Predictor GUI should open.

---

📓 Notebook

The complete machine learning development process can be found in:

notebooks/loan_Repay.ipynb

The notebook includes data analysis, visualization, model training, evaluation, and feature importance analysis.

---

🔒 Data & Privacy

The dataset included in this repository is intended for educational and portfolio purposes.

Before making the repository public, ensure that the dataset does not contain personally identifiable information, confidential financial information, or data restricted from redistribution.


---

🚀 Future Improvements

Possible future improvements include:

Improve the GUI design and user experience.
Add prediction probability visualization.
Add feature importance visualization directly to the application.
Compare additional machine learning models.
Add more detailed evaluation metrics.
Deploy the application as a web application.
Add a database for storing prediction records.
Add user authentication.
Develop an interactive loan analysis dashboard.

---

👩‍💻 Author

Mehrosh Maryam

Data Science Student | Machine Learning & AI

GitHub:
https://github.com/mehroshmaryam-commits

---

⭐ Project Status

Completed — Educational Machine Learning Project

This project was developed as part of my practical learning in Data Science and Machine Learning.
