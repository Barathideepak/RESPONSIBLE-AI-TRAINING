# def chatbot():
#     print("Hello! Type 'bye' to exit.")
    
#     while True:
#         user_input = input("You: ").lower()
        
#         if user_input == "hello":
#             print("Bot: Hi there!")
#         elif user_input == "how are you":
#             print("Bot: I'm fine! How can I help you?")
#         elif user_input == "bye":
#             print("Bot: Goodbye!")
#             break
#         else:
#             print("Bot: I don't understand that.")

# chatbot()  

# from sklearn.tree import DecisionTreeClassifier, plot_tree
# from sklearn.datasets import load_iris
# import matplotlib.pyplot as plt

# # Load data
# iris = load_iris()
# X, y = iris.data, iris.target

# # Train a shallow tree for high interpretability
# clf = DecisionTreeClassifier(max_depth=3)
# clf.fit(X, y)

# # Plot the tree
# plt.figure(figsize=(12, 8))
# plot_tree(clf, feature_names=iris.feature_names,
#           class_names=iris.target_names,
#           filled=True)
# plt.show()

# import shap
# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.datasets import load_breast_cancer
# from sklearn.model_selection import train_test_split

# # Load dataset
# data = load_breast_cancer()
# X = pd.DataFrame(data.data, columns=data.feature_names)
# y = pd.Series(data.target)

# # Split dataset
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Train model
# model = RandomForestClassifier(random_state=42)
# model.fit(X_train, y_train)

# # Create explainer
# explainer = shap.Explainer(model, X_train)

# # Get SHAP values
# shap_values = explainer(X_test)

# # 🔥 VERY IMPORTANT: Select class 1 properly
# shap_class1 = shap_values[:, :, 1]

# # Global Feature Importance
# shap.plots.bar(shap_class1)

# # Detailed Beeswarm Plot
# shap.plots.beeswarm(shap_class1)

# plt.show()



# import lime
# import lime.lime_tabular
# import pandas as pd
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.datasets import load_breast_cancer
# from sklearn.model_selection import train_test_split

# # 1. Load dataset
# data = load_breast_cancer()
# X = pd.DataFrame(data.data, columns=data.feature_names)
# y = pd.Series(data.target)

# # 2. Split dataset
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # 3. Train model
# clf = RandomForestClassifier(random_state=42)
# clf.fit(X_train, y_train)

# # 4. Initialize LIME Explainer
# lime_exp = lime.lime_tabular.LimeTabularExplainer(
#     training_data=X_train.values,
#     feature_names=list(X.columns),
#     class_names=["benign", "malignant"],
#     mode="classification"
# )

# # 5. Explain one test instance
# i = 0

# exp = lime_exp.explain_instance(
#     X_test.iloc[i].values,
#     lambda x: clf.predict_proba(pd.DataFrame(x, columns=X.columns))
# )

# print("\nLIME Explanation for Test Instance 0:\n")
# print(exp.as_list())

# import pandas as pd
# import re

# # Sample dataset
# data = {
#     'Name': ['Alice', 'Bob', 'Charlie'],
#     'Email': ['alice@email.com', 'bob@work.com', 'charlie@home.com'],
#     'Feature': [10, 20, 30]
# }

# df = pd.DataFrame(data)

# # Masking emails to protect privacy
# def mask_email(email):
#     return re.sub(r'(?<=.{2}).(?=.*@)', '*', email)

# df['Email'] = df['Email'].apply(mask_email)

# print(df)


# import numpy as np

# # Original salary data
# salaries = np.array([50000, 60000, 1000000, 55000])  # 1M is an outlier

# # Add Laplace noise to provide differential privacy
# def add_laplace_noise(data, sensitivity, epsilon):
#     beta = sensitivity / epsilon
#     noise = np.random.laplace(0, beta, len(data))
#     return data + noise

# # Sensitive query: Average salary
# sensitive_avg = np.mean(salaries)

# # Private average with noise
# private_avg = np.mean(add_laplace_noise(salaries, sensitivity=1000000, epsilon=1))

# print(f"True Average: {sensitive_avg}")
# print(f"Private Average: {private_avg}")



# import pandas as pd
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.metrics import accuracy_score
# from fairlearn.metrics import MetricFrame, demographic_parity_difference
# from fairlearn.datasets import fetch_adult

# # Load dataset
# data = fetch_adult(as_frame=True)
# df = data.frame

# # Features and target
# X = df.drop("class", axis=1)
# y = df["class"]

# # Sensitive feature
# sensitive_features = df[["age"]].copy()

# # Create age groups
# sensitive_features["age_group"] = sensitive_features["age"].apply(
#     lambda x: "old" if x >= 40 else "young"
# )

# print(df.head())

# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# from sklearn import metrics

# data = {
#     "age": [25, 40, 35, 50, 28],
#     "sex": ["M", "F", "M", "F", "M"],
#     "income": [30000, 50000, 45000, 60000, 32000],
#     "loan_status": [1, 0, 1, 1, 0],
#     "zip_code": [10101, 10102, 10101, 10103, 10102]
# }

# df = pd.DataFrame(data)
# print(df)

# protected_attribute = "sex"
# outcome = "loan_status"

# correlation = df.groupby([protected_attribute, "zip_code"]).size().unstack(fill_value=0)
# print(correlation)

# features = ["age", "income", "zip_code"]
# X = df[features]
# y = df[outcome]

# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.3, random_state=42, stratify=y
# )

# model = LogisticRegression()
# model.fit(X_train, y_train)

# y_pred = model.predict(X_test)

# accuracy = metrics.accuracy_score(y_test, y_pred)

# print("Predictions:", y_pred)
# print("Accuracy:", accuracy)


# import sklearn
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.datasets import load_iris
# import shap

# # 1. Train a simple model
# X, y = load_iris(return_X_y=True)
# model = RandomForestClassifier().fit(X, y)

# # 2. Use SHAP to explain the model's predictions
# explainer = shap.TreeExplainer(model)
# shap_values = explainer.shap_values(X)

# # 3. Visualize the prediction for the first sample
# # This shows which features (e.g., petal length) pushed the 
# # model toward a certain prediction.
# shap.summary_plot(shap_values[0], X)
# print("The 'Black Box' is now interpretable!")
________________________________________
# import logging
# from typing import Union

# # Policy 2: Configure structured logging
# logging.basicConfig(
#     level=logging.INFO,
#     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
# )
# logger = logging.getLogger(__name__)

# # Policy 1 & 4: Defensive programming and type hinting
# def process_user_data(user_id: int, age: Union[int, str]) -> bool:
#     """Processes user data with validation and exception handling."""
#     try:
#         # Validate input (Policy 1)
#         if not isinstance(user_id, int) or user_id <= 0:
#             raise ValueError("Invalid user_id")
        
#         # Data casting with error handling (Policy 3)
#         age = int(age) 
        
#         # Logic
#         logger.info(f"Processing user {user_id} with age {age}")
#         return True

#     except ValueError as e:
#         # Policy 3: Specific error logging
#         logger.error(f"Value Error: {e}")
#         return False
#     except Exception as e:
#         # Catch unexpected errors
#         logger.critical(f"Unexpected error: {e}")
#         return False

# # Example Usage
# process_user_data(101, "25")  # Valid
# process_user_data(-1, "25")   # Triggers ValueError log
# process_user_data(102, "twenty") # Triggers ValueError log




# import pandas as pd
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import StandardScaler
# from sklearn.linear_model import LogisticRegression
# from sklearn.metrics import accuracy_score
# from fairlearn.metrics import MetricFrame, selection_rate_difference
# from fairlearn.preprocessing import CorrelationRemover
# from diffprivlib.models import LogisticRegression as DPLoReg
# import shap


# np.random.seed(42)
# n_samples = 1000
# # Sensitive feature: Gender (0=Female, 1=Male)
# gender = np.random.binomial(1, 0.5, n_samples)
# income = np.random.normal(50000, 15000, n_samples)
# # Introducing bias: Higher income for males, lower for females
# income = income + (gender * 10000)
# # Target: Loan Approved (1) or Denied (0)
# loan_approved = (income + np.random.normal(0, 10000, n_samples) > 55000).astype(int)

# data = pd.DataFrame({'gender': gender, 'income': income, 'loan_approved': loan_approved})
# X = data[['gender', 'income']]
# y = data['loan_approved']
# sensitive_feature = data['gender'] # 0=Female (Unprivileged), 1=Male (Privileged)

# X_train, X_test, y_train, y_test, s_train, s_test = train_test_split(
#     X, y, sensitive_feature, test_size=0.3, random_state=42
# )

# scaler = StandardScaler()
# X_train_scaled = scaler.fit_transform(X_train)
# X_test_scaled = scaler.transform(X_test)

# # --- Check Initial Bias (Fairness) ---
# lr = LogisticRegression(solver='liblinear')
# lr.fit(X_train_scaled, y_train)
# preds = lr.predict(X_test_scaled)

# print("--- Initial Model (Before Fairness & Privacy) ---")
# print(f"Accuracy: {accuracy_score(y_test, preds):.2f}")
# # Selection Rate Difference: Should be close to 0 for fairness
# sr_diff = selection_rate_difference(y_test, preds, sensitive_features=s_test)
# print(f"Selection Rate Difference (Bias): {sr_diff:.2f}")

# # ==========================================
# # 2. Mitigate Bias (Fairness)
# # ==========================================
# # Remove correlation between gender and income
# cr = CorrelationRemover(sensitive_feature_ids=['gender'])
# X_train_fair = cr.fit_transform(X_train)
# X_test_fair = cr.transform(X_test)

# # ==========================================
# # 3. Privacy (Differential Privacy)
# # ==========================================
# # Using diffprivlib to train a DP-Logistic Regression
# dp_lr = DPLoReg(epsilon=1.0, data_norm=10) # Lower epsilon = higher privacy
# dp_lr.fit(X_train_fair, y_train)
# dp_preds = dp_lr.predict(X_test_fair)

# print("\n--- Model After Fairness Mitigation & Differential Privacy ---")
# print(f"DP Accuracy: {accuracy_score(y_test, dp_preds):.2f}")
# dp_sr_diff = selection_rate_difference(y_test, dp_preds, sensitive_features=s_test)
# print(f"New Selection Rate Difference: {dp_sr_diff:.2f}")

# # ==========================================
# # 4. Explainability (SHAP)
# # ==========================================
# print("\n--- Explainability (SHAP values) ---")
# explainer = shap.LinearExplainer(dp_lr, X_train_fair)
# shap_values = explainer.shap_values(X_test_fair)
# # Showing top features impacting the prediction
# shap.summary_plot(shap_values, X_test_fair, feature_names=['gender', 'income'], plot_type="bar")

# # ==========================================
# # 5. Robustness Test
# # ==========================================
# # Introduce noise to the income data (e.g., fraudulent entries)
# X_test_corrupted = X_test_fair.copy()
# X_test_corrupted[:, 1] = X_test_corrupted[:, 1] + np.random.normal(0, 5, X_test_corrupted.shape[0])

# robust_preds = dp_lr.predict(X_test_corrupted)
# print("\n--- Robustness Test ---")
# print(f"Accuracy with corrupted data: {accuracy_score(y_test, robust_preds):.2f}")
# print("The DP model should show similar performance despite noise.")

