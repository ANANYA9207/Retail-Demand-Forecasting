# AI-Driven Retail Demand Forecasting and Inventory Optimization Using Machine Learning

## Project Overview

This project focuses on predicting Walmart's weekly sales using Machine Learning techniques. Historical sales data, store information, promotional markdowns, and holiday details are analyzed to identify patterns affecting sales performance.

Multiple regression algorithms are implemented and compared to identify the best-performing model. The final Random Forest Regressor model is integrated into a Flask web application that predicts weekly sales and categorizes demand into Low, Medium, and High levels to support inventory management decisions.

## Objectives

- Analyze historical Walmart sales data.
- Clean and preprocess the dataset.
- Handle missing values and outliers.
- Perform feature engineering and data visualization.
- Develop and compare multiple machine learning models.
- Predict weekly sales using the best-performing model.
- Categorize predicted demand and provide inventory recommendations.
- Deploy the prediction system using Flask.

## Dataset

**Dataset:** Walmart Recruiting - Store Sales Forecasting

**Source:** [Kaggle - Walmart Store Sales Forecasting](https://www.kaggle.com/competitions/walmart-recruiting-store-sales-forecasting/data)

The dataset contains historical Walmart sales information from 2010 to 2012.

### Dataset Files

- `train.csv` – Historical sales data.
- `test.csv` – Data used for prediction.
- `features.csv` – Store-related features, markdowns, and economic information.
- `stores.csv` – Store information, including store type and size.

### Important Features

- Store
- Dept
- Date
- Weekly_Sales
- IsHoliday
- Temperature
- Fuel_Price
- MarkDown1–MarkDown5
- CPI
- Unemployment
- Type
- Size

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning and evaluation |
| XGBoost | Gradient boosting regression |
| Flask | Web application development |
| Joblib | Saving and loading trained models |

## Data Preprocessing

The following preprocessing techniques were performed:

- Merged train, stores, and features datasets.
- Handled missing values in markdown features by replacing them with zero.
- Detected and removed extreme outliers using the IQR method.
- Extracted Year, Month, and Day from the Date column.
- Encoded categorical features.
- Applied StandardScaler for numerical feature scaling.

## Exploratory Data Analysis

Data analysis and visualization were performed to understand sales patterns and relationships between features.

Visualizations include:

- Weekly sales distribution before and after preprocessing.
- Outlier detection using boxplots.
- Holiday vs. non-holiday sales comparison.
- Average monthly sales trends.
- Store size vs. weekly sales.
- Correlation heatmap.
- Actual vs. predicted sales.
- Machine learning model performance comparison.

## Machine Learning Models

Four regression algorithms were implemented and evaluated:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. XGBoost Regressor

### Model Performance

| Model | R² Score |
|---|---:|
| Linear Regression | 0.057 |
| Decision Tree Regressor | 0.945 |
| Random Forest Regressor | **0.969** |
| XGBoost Regressor | 0.868 |

**Best Model: Random Forest Regressor**

Random Forest achieved the highest R² score of **0.969 (96.9%)**, making it the selected model for the final prediction system.

### Evaluation Metrics

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

## Web Application

The trained Random Forest model is deployed using Flask.

### Key Features

- User input for store and department details.
- Weekly sales prediction.
- Demand categorization into Low, Medium, and High.
- Inventory recommendations based on predicted demand.
- Interactive web-based interface.

### Example Prediction

- Store: 3
- Department: 4
- Predicted Weekly Sales: $7,984.12
- Demand Level: Medium Sales
- Recommendation: Maintain normal inventory levels.

## Project Structure

```text
Retail-Demand-Forecasting/
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── app.py
├── model_training.ipynb
├── model_info.pkl
├── sales_model.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: Adjust the file names and folders above to match your actual GitHub repository.*

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/ANANYA9207/Retail-Denand-Forecasting.git
```

### 2. Navigate to the Project Directory

```bash
cd Retail-Denand-Forecasting
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000/
```

## Conclusion

This project demonstrates the application of Machine Learning in retail demand forecasting and inventory optimization. Among the implemented models, Random Forest Regressor achieved the best performance with an R² score of 96.9%.

The Flask-based web application provides an interactive way to predict weekly sales, classify demand levels, and generate inventory recommendations. This system can help retail businesses make better inventory decisions, reduce overstocking and stock shortages, and improve customer satisfaction.


---

**Technologies:** Python | Machine Learning | Random Forest | XGBoost | Pandas | Scikit-learn | Flask
