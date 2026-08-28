💳 Loan Repayment Predictor

A machine learning-based application that predicts loan repayment outcomes using borrower financial and credit-related information.

The project combines a trained machine learning model with a simple graphical user interface (GUI), allowing users to enter loan and financial details and receive a prediction.

---

📌 Project Overview

Loan repayment prediction can help financial institutions assess the likelihood of a borrower successfully repaying a loan.

This project uses machine learning to analyze factors such as:

* Age
* Annual income
* Monthly income
* Debt-to-income ratio
* Credit score
* Loan amount
* Interest rate
* Loan term
* Number of open accounts
* Total credit limit
* Current balance
* Delinquency history
* Public records
* Number of delinquencies

The trained model processes these features and produces a loan repayment prediction through a user-friendly GUI.

---

🎯 Objectives

The main objectives of this project are to:

* Build a machine learning model for loan repayment prediction.
* Preprocess financial and credit-related features.
* Train and save the machine learning model.
* Save the preprocessing components required for prediction.
* Develop a graphical user interface for users to enter loan information.
* Use the trained model to generate predictions from new input data.

---

🧠 Machine Learning Workflow

The project follows a typical machine learning workflow:

Dataset
   ↓
Data Preparation
   ↓
Feature Processing
   ↓
Model Training
   ↓
Model Evaluation
   ↓
Model & Preprocessing Components Saved
   ↓
GUI Application
   ↓
User Input
   ↓
Prediction



🖥️ Application

The project includes a graphical user interface where users can enter financial and credit information.

The application uses the previously trained model and preprocessing components to generate a prediction.

Main components

* Loan Model — trained machine learning model
* Scaler — preprocessing/scaling component
* Features — saved feature information required by the model
* GUI — interface for entering user information and displaying predictions

---

🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Tkinter
* Jupyter Notebook
* Pickle
* Git & GitHub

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
│
└── .gitignore


`data/`

Contains the dataset used for the project.

`gui/`

Contains the graphical user interface application.

`models/`

Contains the trained machine learning model and saved preprocessing components.

`notebooks/`

Contains the Jupyter Notebook used during the machine learning development process.

`reports/`

Reserved for project reports and documentation.

---

▶️ How to Run

1. Clone the repository


git clone https://github.com/mehroshmaryam-commits/loan-repayment-predictor.git


2. Navigate to the project


cd loan-repayment-predictor


3. Install the required libraries


pip install pandas numpy scikit-learn


Tkinter is normally included with standard Python installations on Windows.

4. Run the application


python gui/app.py


The loan repayment prediction GUI should open.

---

📊 Model Evaluation

Three classification models were trained and compared:

| Model               | Accuracy | Weighted F1-Score |
|---                  |---:      |---:               |
| Logistic Regression | 89%      | 0.88              |
| Decision Tree       | 90%      | 0.89              |
| Random Forest       | 90%      | 0.89              |

Final Model

The **Decision Tree classifier** was selected as the final model used by the application.

It achieved:

- **Accuracy:** 90%
- **Weighted Precision:** 0.91
- **Weighted Recall:** 0.90
- **Weighted F1-Score:** 0.89

Random Forest achieved the same overall accuracy of 90%, while the Decision Tree was selected for the final application.

---

🔍 Feature Importance

The feature importance analysis showed that several financial and employment-related variables contributed strongly to the model's predictions.

The most important features included:

1. Employment status — Unemployed
2. Debt-to-income ratio
3. Credit score
4. Employment status — Student
5. Employment status — Retired
6. Total credit limit
7. Interest rate
8. Loan amount
9. Installment
10. Grade/Subgrade

The results indicate that **employment status, debt-to-income ratio, and credit score** were particularly influential features in the trained model.
---

📓 Notebook

The machine learning development and experimentation can be found in:

notebooks/loan_Repay.ipynb

The notebook contains the analysis and model development process used for the project.

---

🔒 Data & Privacy

The dataset included in this repository is intended for educational/project purposes.

If this repository is made public, ensure that the dataset does not contain personally identifiable information, confidential financial information, or data that is restricted from redistribution.

---

🚀 Future Improvements

Possible improvements include:

* Add probability/confidence visualization.
* Improve the GUI design.
* Add more model comparison and evaluation metrics.
* Add feature importance visualization.
* Deploy the application as a web application.
* Add a database for storing prediction records.
* Add user authentication.
* Develop an interactive dashboard for loan analysis.

---

👩‍💻 Author

Mehrosh Maryam

Data Science Student | Machine Learning & AI

GitHub:
https://github.com/mehroshmaryam-commits

---

⭐ Project Status

Completed — Educational Machine Learning Project

This project was developed as part of my learning and practical work in Data Science and Machine Learning.
