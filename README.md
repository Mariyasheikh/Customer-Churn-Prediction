# 📊 Customer Churn Prediction (Data Analytics Project)

This project is developed as part of my journey in **Data Analytics**.  
It focuses on analyzing customer behavior, identifying churn patterns, and building a predictive tool that helps businesses take **data-driven decisions** to retain customers.

---

## 🎯 Project Objective
The goal of this project is to:
- Understand **why customers leave (churn)** through data analysis
- Identify **key factors** affecting churn such as contract type, monthly charges, and tenure
- Build a **machine learning model** to predict churn
- Present findings and predictions in an **interactive dashboard**

---

## 🔑 Key Insights (from Data Analysis)
- Customers with **month-to-month contracts** are more likely to churn.  
- **High monthly charges** increase churn probability.  
- Customers with **longer tenure** are less likely to leave.  
- Certain demographics (e.g., senior citizens) show slightly higher churn.  

These insights help companies create better **retention strategies**.

---

## 🚀 Features of the App
- **User Input Form**: Enter customer details and predict if they will churn or stay  
- **Instant Prediction**: The model outputs whether the customer is **likely to churn**  
- **Simple Dashboard**: Clean, professional, and easy to understand  
- **Business Relevance**: Designed for managers or teams to make quick decisions  

---
## 📂 Project Files
📦 Customer Churn Prediction App
 ┣ 📜 app.py                # Streamlit web app
 ┣ 📜 churn_model.pkl       # Trained Machine Learning model
 ┣ 📜 requirements.txt      # Dependencies
 ┣ 📜 README.md             # Project documentation
 ┣ 📂 data/                 # Dataset (if included)
 ┗ 📂 notebooks/            # Jupyter notebooks for EDA & model training

 # Clone the repository  
git clone https://github.com/Mariyasheikh/customer-churn-app.git  

# Move into the project folder  
cd customer-churn-app  

# Install dependencies  
pip install -r requirements.txt  

# Run the app  
streamlit run app.py  

📊 Dataset & EDA

Performed Exploratory Data Analysis (EDA) to identify patterns in customer churn

Key findings:

Customers with higher tenure are less likely to churn

Monthly contracts have the highest churn rate

Features like gender had little impact compared to contract type and monthly charges

🤖 Machine Learning Model

Model used: Logistic Regression / Random Forest / XGBoost (whichever you used)

Achieved XX% accuracy on test data

Model is serialized as churn_model.pkl and used in the app

🎯 Business Impact

Customer churn prediction helps companies:

Retain high-value customers

Reduce acquisition costs

Improve customer satisfaction

Design targeted retention campaigns

👩‍💻 Author

Shaikh Mariya
(Data Analyst) 
