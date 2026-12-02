# from flask import Flask, render_template, request
# import pandas as pd
# import numpy as np
# import joblib

# app = Flask(__name__)

# # load model + info
# model = joblib.load("sales_model.pkl")
# low, high, columns = joblib.load("model_info.pkl")

# # load datasets
# features = pd.read_csv("features.csv")
# stores = pd.read_csv("stores.csv")

# # convert date once
# # features['Date'] = pd.to_datetime(features['Date'])

# # inventory logic
# def inventory_decision(sales):
#     if sales < low:
#         return "Low"
#     elif sales < high:
#         return "Medium"
#     else:
#         return "High"

# def inventory_action(cat):
#     if cat == "Low":
#         return "Reduce Stock"
#     elif cat == "Medium":
#         return "Maintain Stock"
#     else:
#         return "Increase Stock"

# @app.route('/')
# def home():
#     return render_template("index.html")

# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         store = int(request.form['store'])
#         dept = int(request.form['dept'])
#         date = request.form['date']
#         isholiday = request.form['isholiday'] == "True"

#         # create dataframe
#         user_df = pd.DataFrame({
#             'Store': [store],
#             'Dept': [dept],
#             'Date': [date],
#             'IsHoliday': [isholiday]
#         })

#         # convert date
#         user_df['Date'] = pd.to_datetime(user_df['Date'])

#         # merge
#         user_df = user_df.merge(features, on=['Store','Date'], how='left')
#         user_df = user_df.merge(stores, on='Store', how='left')

#         # feature engineering
#         user_df['Year'] = user_df['Date'].dt.year
#         user_df['Month'] = user_df['Date'].dt.month
#         user_df['Week'] = user_df['Date'].dt.isocalendar().week

#         # fill missing
#         md_cols = ['MarkDown1','MarkDown2','MarkDown3','MarkDown4','MarkDown5']
#         user_df[md_cols] = user_df[md_cols].fillna(0)

#         # encoding
#         user_df = pd.get_dummies(user_df, columns=['Type'], drop_first=True)

#         # match columns
#         X_user = user_df.drop(['Date'], axis=1)
#         X_user = X_user.reindex(columns=columns, fill_value=0)

#         # prediction
#         pred = model.predict(X_user)
#         pred_sales = np.expm1(pred[0])

#         # category + inventory
#         category = inventory_decision(pred_sales)
#         action = inventory_action(category)

#         return render_template("index.html",
#                                prediction=round(pred_sales,2),
#                                category=category,
#                                action=action)

#     except Exception as e:
#         return str(e)

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import joblib

app = Flask(__name__)

# ============================================
# LOAD MODEL AND REQUIRED FILES
# ============================================

model = joblib.load("sales_model.pkl")

low, high, columns = joblib.load("model_info.pkl")

features = pd.read_csv("features.csv")

stores = pd.read_csv("stores.csv")

# Convert date column

features['Date'] = pd.to_datetime(features['Date'])


# ============================================
# SALES CATEGORY FUNCTION
# ============================================

def sales_category(sales):

    if sales < low:
        return "Low Sales"

    elif sales < high:
        return "Medium Sales"

    else:
        return "High Sales"


# ============================================
# INVENTORY ACTION FUNCTION
# ============================================

def inventory_action(category):

    if category == "Low Sales":
        return "Inventory can be reduced because demand is low."

    elif category == "Medium Sales":
        return "Maintain normal inventory levels."

    else:
        return "Increase inventory to meet high customer demand."


# ============================================
# HOME PAGE
# ============================================

@app.route('/')
def home():

    return render_template("index.html")


# ============================================
# PREDICTION ROUTE
# ============================================

@app.route('/predict', methods=['POST'])

def predict():

    try:

        # ============================================
        # GET USER INPUT
        # ============================================

        store = int(request.form['store'])

        dept = int(request.form['dept'])

        date = request.form['date']

        isholiday = request.form['isholiday'] == "True"


        # ============================================
        # CREATE USER DATAFRAME
        # ============================================

        user_df = pd.DataFrame({

            'Store': [store],

            'Dept': [dept],

            'Date': [date],

            'IsHoliday': [isholiday]

        })


        # Convert date

        user_df['Date'] = pd.to_datetime(user_df['Date'])


        # ============================================
        # MERGE DATASETS
        # ============================================

        user_df = user_df.merge(
            features,
            on=['Store', 'Date'],
            how='left'
        )

        user_df = user_df.merge(
            stores,
            on='Store',
            how='left'
        )


        # ============================================
        # FEATURE ENGINEERING
        # ============================================

        user_df['Year'] = user_df['Date'].dt.year

        user_df['Month'] = user_df['Date'].dt.month

        user_df['Week'] = user_df['Date'].dt.isocalendar().week


        # ============================================
        # HANDLE MISSING VALUES
        # ============================================

        markdown_cols = [
            'MarkDown1',
            'MarkDown2',
            'MarkDown3',
            'MarkDown4',
            'MarkDown5'
        ]

        user_df[markdown_cols] = user_df[
            markdown_cols
        ].fillna(0)


        # ============================================
        # ENCODING
        # ============================================

        user_df = pd.get_dummies(
            user_df,
            columns=['Type'],
            drop_first=True
        )


        # ============================================
        # MATCH TRAINING COLUMNS
        # ============================================

        X_user = user_df.drop(['Date'], axis=1)

        X_user = X_user.reindex(
            columns=columns,
            fill_value=0
        )


        # ============================================
        # PREDICT SALES
        # ============================================

        prediction = model.predict(X_user)

        predicted_sales = np.expm1(prediction[0])


        # ============================================
        # SALES CATEGORY
        # ============================================

        category = sales_category(predicted_sales)

        action = inventory_action(category)


        # ============================================
        # FINAL USER FRIENDLY MESSAGE
        # ============================================

        final_message = f"""
        The predicted weekly sales for 
        Store {store} and Department {dept}
        is approximately ${predicted_sales:,.2f}.

        Sales Performance: {category}

        Recommendation:
        {action}
        """


        # ============================================
        # RETURN RESULT
        # ============================================

        return render_template(

            "index.html",

            prediction=round(predicted_sales, 2),

            category=category,

            action=action,

            message=final_message

        )


    except Exception as e:

        return f"Error : {str(e)}"


# ============================================
# RUN APPLICATION
# ============================================

if __name__ == "__main__":

    app.run(host='0.0.0.0', port=5000, debug=True)