import pandas as pd
import numpy as np
import argparse
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import warnings

warnings.filterwarnings('ignore')

def auto_select_target(df):
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if not numeric_cols.any():
        raise ValueError("No numeric columns found in the DataFrame.")
    
    target_column = numeric_cols[0]
    for col in numeric_cols:
        if df[col].nunique() > df[target_column].nunique():
            target_column = col
    return target_column

def preprocess_data(df, target_column):
    X = df.drop(columns=[target_column])
    y = df[target_column]
    return X, y

def explore_data(df):
    print("\n--- Data Exploration ---")
    print(f"Dataset contains {df.shape[0]} rows and {df.shape[1]} columns.")
    print("Stats from the data:")
    print(df.describe())
    print("\nTop 5 common values in each categorical column:")
    for col in df.select_dtypes(include=['object']):
        print(f"{col}:")
        print(df[col].value_counts().head(), "\n")

def print_human_readable_results(mse, mae, r2, feature_importance=None, model_type='linear'):
    print("\n--- Human Comprehendable Results ---")
    print(f"Model Type: {model_type}")
    print(f"Mean Squared Error (MSE) is {mse:.2f}.")
    print(f"Mean Absolute Error (MAE) is {mae:.2f}.")
    print(f"R² Score is {r2:.2f}.")
    
    if r2 > 0.75:
        print("This model explains most of the variability in the data.")
    elif 0.5 < r2 <= 0.75:
        print("The model explains a moderate amount of the variability in the data.")
    else:
        print("The model does not explain much of the variability in the data. Consider improving the model.")

    if feature_importance is not None:
        print("\n--- Important Features ---")
        print(feature_importance.sort_values(by="Importance", ascending=False).head(5))

        print("\nActionable Insights:")
        for feature in feature_importance.sort_values(by="Importance", ascending=False).head(3).index:
            print(f"- Feature: {feature}")

def analyze_data(df, model_type='linear'):
    if df.empty:
        print("The DataFrame is empty.")
        return

    print(f"Dataset loaded with {df.shape[0]} rows and {df.shape[1]} columns.")
    print("\nDataset summary:")
    print(df.describe(include='all'))
    print("\nData Types:")
    print(df.dtypes)

    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = pd.to_numeric(df[col], errors='coerce')

    df.fillna(0, inplace=True)

    target_column = auto_select_target(df)
    print(f"\nAutomatically selected target column for analysis: {target_column}")

    X, y = preprocess_data(df, target_column)

    numerical_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_cols = X.select_dtypes(include=['object']).columns.tolist()

    print("\nNumerical columns:", numerical_cols)
    print("Categorical columns:", categorical_cols)

    explore_data(df)

    transformers = []
    if numerical_cols:
        transformers.append(('num', StandardScaler(), numerical_cols))
    if categorical_cols:
        transformers.append(('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols))

    preprocessor = ColumnTransformer(transformers=transformers)

    model_mapping = {
        'linear': LinearRegression(),
        'decision_tree': DecisionTreeRegressor(random_state=42),
        'random_forest': RandomForestRegressor(random_state=42)
    }

    if model_type not in model_mapping:
        raise ValueError("Invalid model type. Choose from 'linear', 'decision_tree', 'random_forest'.")

    model = model_mapping[model_type]
    pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('model', model)])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)

    mse = mean_squared_error(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    feature_importance = None
    if model_type in ['decision_tree', 'random_forest']:
        if categorical_cols:
            feature_names = (numerical_cols +
                             list(pipeline.named_steps['preprocessor']
                                  .named_transformers_['cat']
                                  .get_feature_names_out(categorical_cols)))
        else:
            feature_names = numerical_cols

        feature_importance = pd.DataFrame(
            pipeline.named_steps['model'].feature_importances_, 
            index=feature_names, 
            columns=["Importance"]
        )

    print_human_readable_results(mse, mae, r2, feature_importance, model_type)
    
    return {'Model Type': model_type, 'MSE': mse, 'MAE': mae, 'R²': r2}

def main():
    parser = argparse.ArgumentParser(description="Machine Learning Model")
    parser.add_argument('file', type=str, help='Path to the CSV file')
    args = parser.parse_args()

    try:
        df = pd.read_csv(args.file)
    except Exception as e:
        print(f"Error reading the file: {e}")
        return

    # Collect metrics for all models
    all_metrics = []
    for model_type in ['linear', 'decision_tree', 'random_forest']:
        metrics = analyze_data(df, model_type=model_type)
        all_metrics.append(metrics)

    metrics_df = pd.DataFrame(all_metrics)
    metrics_df.set_index('Model Type', inplace=True)

    # Plotting the metrics
    metrics_df.plot(kind='bar', figsize=(10, 6))
    plt.title('Model Performance Comparison')
    plt.ylabel('Error Metrics')
    plt.xlabel('Model Type')
    plt.xticks(rotation=0)
    plt.legend(title='Metrics', loc='upper right')
    plt.grid(axis='y')
    plt.ylim(0,100)
    plt.show()

if __name__ == "__main__":
    main()
