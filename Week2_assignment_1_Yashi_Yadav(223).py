
# note: comment out rest of the code to run a particular question 

import pandas as pd

# Load dataset
df = pd.read_csv("Dataset 2.csv")

# # Q1
# print("First 5 Records:")
# print(df.head())


# # Q2
# print("\nRows and Columns:")
# print(df.shape)


# # Q3
# print("\nColumn Names:")
# print(df.columns)


# # Q4
# print("\nNumerical Features:")
# print(df.select_dtypes(include=['int64','float64']).columns)

# print("\nCategorical Features:")
# print(df.select_dtypes(include=['object']).columns)


# # Q5
# print("\nMissing Values:")
# print(df.isnull().sum())


# # Q6
# print("Average Age:", df['Age'].mean())


# # Q7
# print("Average Watch Hours:",
#       df['WatchHoursPerWeek'].mean())


# # Q8
# print("Average Monthly Spend:",
#       df['MonthlySpend'].mean())


# # Q9
# print("\nSubscription Counts:")
# print(df['SubscriptionType'].value_counts())


# # Q10
# renewed_percentage = (
#     (df['SubscriptionRenewed'] == 'Yes').mean()
# ) * 100

# print("Renewal Percentage:",
#       renewed_percentage)



# #11
# from sklearn.preprocessing import LabelEncoder

# le = LabelEncoder()

# df_encoded = df.copy()

# for col in df_encoded.select_dtypes(include='object').columns:
#     df_encoded[col] = le.fit_transform(df_encoded[col])

# print(df_encoded.head())



# #12
# X = df_encoded.drop('SubscriptionRenewed', axis=1)

# y = df_encoded['SubscriptionRenewed']

# print("Features:")
# print(X.head())

# print("\nTarget:")
# print(y.head())


# #13
# from sklearn.model_selection import train_test_split

# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42
# )

# print(X_train.shape)
# print(X_test.shape)


# #14
# from sklearn.tree import DecisionTreeClassifier

# dt = DecisionTreeClassifier(random_state=42)

# dt.fit(X_train, y_train)

# y_pred_dt = dt.predict(X_test)


# #15
# from sklearn.metrics import accuracy_score

# accuracy_dt = accuracy_score(y_test, y_pred_dt)

# print("Decision Tree Accuracy:",
#       accuracy_dt)


# #16
# from sklearn.metrics import confusion_matrix

# cm = confusion_matrix(y_test, y_pred_dt)

# print("Confusion Matrix:")
# print(cm)


# #17
# from sklearn.neighbors import KNeighborsClassifier

# knn = KNeighborsClassifier(n_neighbors=5)

# knn.fit(X_train, y_train)

# y_pred_knn = knn.predict(X_test)


# #18
# accuracy_knn = accuracy_score(
#     y_test,
#     y_pred_knn
# )

# print("Decision Tree Accuracy:",
#       accuracy_dt)

# print("KNN Accuracy:",
#       accuracy_knn)

# if accuracy_knn > accuracy_dt:
#     print("KNN performed better")
# else:
#     print("Decision Tree performed better")


#     #19
# from sklearn.linear_model import LinearRegression

# X_reg = df_encoded.drop('MonthlySpend', axis=1)

# y_reg = df_encoded['MonthlySpend']

# X_train_reg, X_test_reg, y_train_reg, y_test_reg = train_test_split(
#     X_reg,
#     y_reg,
#     test_size=0.2,
#     random_state=42
# )

# lr = LinearRegression()

# lr.fit(X_train_reg, y_train_reg)


# #20
# new_user = [1001, 25, 0, 1, 15, 2, 0, 10, 1]

# prediction = lr.predict([new_user])

# print("Predicted Monthly Spend:",
#       prediction[0])




#Business Reflection Answers

#1. From the dataset, it seems that factors like subscription type, watch hours per week, monthly spending, and number of devices used may affect subscription renewal. Users who spend more time watching content and have higher subscription plans are more likely to renew their subscriptions.

#2. Subscription renewal is a classification problem because the output has only two possible values: Yes or No. The model needs to classify users into one of these categories based on their data.

#3. Monthly spending is a regression problem because it is a numerical value. The model predicts the amount a user is likely to spend, which can be any value within a range rather than a fixed category.

#4.After comparing the accuracy of both models, KNN performed better than the Decision Tree model because it achieved a higher accuracy score on the test data.

#5. The platform can use these predictions to identify users who may not renew their subscriptions. It can then offer discounts, personalized recommendations, or special offers to encourage those users to continue their subscriptions. This can help increase customer retention and revenue.