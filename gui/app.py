import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import joblib


# ============================================================
# 1. LOAD MODEL
# ============================================================

model = joblib.load("models/loan_model.pkl")
scaler = joblib.load("models/scaler.pkl")
features = joblib.load("models/features.pkl")


# ============================================================
# 2. MAIN WINDOW
# ============================================================

root = tk.Tk()

root.title("Loan Repayment Predictor")
root.geometry("800x700")
root.configure(bg="white")


# ============================================================
# 3. SCROLLABLE AREA
# ============================================================

canvas = tk.Canvas(
    root,
    bg="white",
    highlightthickness=0
)

scrollbar = ttk.Scrollbar(
    root,
    orient="vertical",
    command=canvas.yview
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

scrollbar.pack(
    side="right",
    fill="y"
)

canvas.pack(
    side="left",
    fill="both",
    expand=True
)


# Frame inside canvas
main_frame = tk.Frame(
    canvas,
    bg="white"
)

canvas_window = canvas.create_window(
    (0, 0),
    window=main_frame,
    anchor="nw"
)


# Update scroll region
def update_scroll_region(event):

    canvas.configure(
        scrollregion=canvas.bbox("all")
    )


main_frame.bind(
    "<Configure>",
    update_scroll_region
)


# Make inner frame same width as window
def resize_frame(event):

    canvas.itemconfig(
        canvas_window,
        width=event.width
    )


canvas.bind(
    "<Configure>",
    resize_frame
)


# ============================================================
# 4. TITLE
# ============================================================

title = tk.Label(
    main_frame,
    text="Loan Repayment Predictor",
    font=("Arial", 24, "bold"),
    bg="white",
    fg="darkblue"
)

title.pack(pady=20)


# ============================================================
# 5. NUMERICAL FIELDS
# ============================================================

numeric_fields = [
    "Age",
    "Annual Income",
    "Monthly Income",
    "Debt To Income Ratio",
    "Credit Score",
    "Loan Amount",
    "Interest Rate",
    "Loan Term",
    "Installment",
    "Number of Open Accounts",
    "Total Credit Limit",
    "Current Balance",
    "Delinquency History",
    "Public Records",
    "Number of Delinquencies"
]

entries = {}


for field in numeric_fields:

    frame = tk.Frame(
        main_frame,
        bg="white"
    )

    frame.pack(pady=4)

    label = tk.Label(
        frame,
        text=field + ":",
        width=30,
        anchor="w",
        bg="white",
        font=("Arial", 10)
    )

    label.pack(side="left")

    entry = tk.Entry(
        frame,
        width=25,
        font=("Arial", 10)
    )

    entry.pack(side="left")

    entries[field] = entry


# ============================================================
# 6. DROPDOWN HELPER FUNCTION
# ============================================================

dropdowns = {}


def create_dropdown(label_text, values, default):

    frame = tk.Frame(
        main_frame,
        bg="white"
    )

    frame.pack(pady=4)

    label = tk.Label(
        frame,
        text=label_text + ":",
        width=30,
        anchor="w",
        bg="white",
        font=("Arial", 10)
    )

    label.pack(side="left")

    combo = ttk.Combobox(
        frame,
        values=values,
        width=23,
        state="readonly"
    )

    combo.pack(side="left")

    combo.set(default)

    dropdowns[label_text] = combo


# ============================================================
# 7. CATEGORICAL DROPDOWNS
# ============================================================

create_dropdown(
    "Gender",
    ["Female", "Male", "Other"],
    "Female"
)

create_dropdown(
    "Marital Status",
    ["Divorced", "Married", "Single", "Widowed"],
    "Single"
)

create_dropdown(
    "Education Level",
    [
        "Bachelor's",
        "High School",
        "Master's",
        "Other",
        "PhD"
    ],
    "Bachelor's"
)

create_dropdown(
    "Employment Status",
    [
        "Full-time",
        "Retired",
        "Self-employed",
        "Student",
        "Unemployed"
    ],
    "Full-time"
)

create_dropdown(
    "Loan Purpose",
    [
        "Business",
        "Car",
        "Debt consolidation",
        "Education",
        "Home",
        "Medical",
        "Other",
        "Vacation"
    ],
    "Business"
)


# Grade/Subgrade

grade_values = ["A1"]

for letter in ["A", "B", "C", "D", "E", "F"]:

    for number in range(1, 6):

        grade_values.append(
            letter + str(number)
        )


create_dropdown(
    "Grade/Subgrade",
    grade_values,
    "A1"
)


create_dropdown(
    "Credit Category",
    [
        "Poor",
        "Fair",
        "Good",
        "Very Good",
        "Excellent"
    ],
    "Good"
)


# ============================================================
# 8. PREDICTION FUNCTION
# ============================================================

def predict_loan():

    try:

        age = float(entries["Age"].get())
        annual_income = float(entries["Annual Income"].get())
        monthly_income = float(entries["Monthly Income"].get())
        dti = float(entries["Debt To Income Ratio"].get())
        credit_score = float(entries["Credit Score"].get())
        loan_amount = float(entries["Loan Amount"].get())
        interest_rate = float(entries["Interest Rate"].get())
        loan_term = float(entries["Loan Term"].get())
        installment = float(entries["Installment"].get())

        open_accounts = float(
            entries["Number of Open Accounts"].get()
        )

        total_credit_limit = float(
            entries["Total Credit Limit"].get()
        )

        current_balance = float(
            entries["Current Balance"].get()
        )

        delinquency_history = float(
            entries["Delinquency History"].get()
        )

        public_records = float(
            entries["Public Records"].get()
        )

        num_delinquencies = float(
            entries["Number of Delinquencies"].get()
        )


        # Prevent division by zero

        if annual_income == 0:
            raise ValueError(
                "Annual income cannot be zero."
            )

        if monthly_income == 0:
            raise ValueError(
                "Monthly income cannot be zero."
            )

        if total_credit_limit == 0:
            raise ValueError(
                "Total credit limit cannot be zero."
            )


        # Engineered features

        loan_to_income_ratio = (
            loan_amount / annual_income
        )

        installment_income_ratio = (
            installment / monthly_income
        )

        credit_utilization = (
            current_balance / total_credit_limit
        )


        # Base input

        input_data = {

            "age": age,
            "annual_income": annual_income,
            "monthly_income": monthly_income,
            "debt_to_income_ratio": dti,
            "credit_score": credit_score,
            "loan_amount": loan_amount,
            "interest_rate": interest_rate,
            "loan_term": loan_term,
            "installment": installment,
            "num_of_open_accounts": open_accounts,
            "total_credit_limit": total_credit_limit,
            "current_balance": current_balance,
            "delinquency_history": delinquency_history,
            "public_records": public_records,
            "num_of_delinquencies": num_delinquencies,
            "loan_to_income_ratio": loan_to_income_ratio,
            "installment_income_ratio": installment_income_ratio,
            "credit_utilization": credit_utilization
        }


        input_df = pd.DataFrame(
            [input_data]
        )


        # Create missing model features

        for feature in features:

            if feature not in input_df.columns:

                input_df[feature] = 0


        # Selected categorical values

        selected = {

            "gender_": dropdowns["Gender"].get(),

            "marital_status_": dropdowns["Marital Status"].get(),

            "education_level_": dropdowns["Education Level"].get(),

            "employment_status_": dropdowns["Employment Status"].get(),

            "loan_purpose_": dropdowns["Loan Purpose"].get(),

            "grade_subgrade_": dropdowns["Grade/Subgrade"].get(),

            "credit_category_": dropdowns["Credit Category"].get()
        }


        for prefix, value in selected.items():

            column = prefix + value

            if column in input_df.columns:

                input_df[column] = 1


        # Correct column order

        input_df = input_df[features]


        # Numerical columns

        numerical_cols = [
            "age",
            "annual_income",
            "monthly_income",
            "debt_to_income_ratio",
            "credit_score",
            "loan_amount",
            "interest_rate",
            "loan_term",
            "installment",
            "num_of_open_accounts",
            "total_credit_limit",
            "current_balance",
            "delinquency_history",
            "public_records",
            "num_of_delinquencies",
            "loan_to_income_ratio",
            "installment_income_ratio",
            "credit_utilization"
        ]


        input_df[numerical_cols] = scaler.transform(
            input_df[numerical_cols]
        )


        # Prediction

        prediction = model.predict(
            input_df
        )[0]

        probability = model.predict_proba(
            input_df
        )[0][1]


        # Result

        if prediction == 1:

            result_label.config(
                text=(
                    "Loan Likely To Be Repaid ✅\n"
                    f"Probability: {probability:.2%}"
                ),
                fg="green"
            )

        else:

            result_label.config(
                text=(
                    "High Risk Of Default ❌\n"
                    f"Probability of repayment: "
                    f"{probability:.2%}"
                ),
                fg="red"
            )


    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter valid values in all fields."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )


# ============================================================
# 9. PREDICT BUTTON
# ============================================================

predict_btn = tk.Button(
    main_frame,
    text="Predict Loan Status",
    font=("Arial", 13, "bold"),
    bg="darkblue",
    fg="white",
    padx=25,
    pady=10,
    command=predict_loan
)

predict_btn.pack(pady=20)


# ============================================================
# 10. RESULT
# ============================================================

result_label = tk.Label(
    main_frame,
    text="",
    font=("Arial", 15, "bold"),
    bg="white"
)

result_label.pack(pady=15)


# ============================================================
# 11. START APPLICATION
# ============================================================

root.mainloop()