import pandas as pd

# Function to read data from two sheets of the same Excel file
def read_excel_data(file_path, sheet1_name, sheet2_name):
    # Read each sheet into a Pandas DataFrame
    sheet1_df = pd.read_excel(file_path, sheet_name=sheet1_name)
    sheet2_df = pd.read_excel(file_path, sheet_name=sheet2_name)
    
    return sheet1_df, sheet2_df

# Perform basic analysis
def analyze_data(sheet1_df, sheet2_df):
    # Example Analysis 1: Compare common columns if they exist
    common_columns = set(sheet1_df.columns).intersection(set(sheet2_df.columns))
    if common_columns:
        print(f"Common columns between both sheets: {common_columns}")
        
        # Convert set to list before using as column indexer
        common_columns_list = list(common_columns)
        print("Comparing first 5 rows from common columns in both sheets:")
        print(pd.merge(sheet1_df[common_columns_list], sheet2_df[common_columns_list], how='inner').head())

    # Example Analysis 2: Calculate statistics for numerical columns
    print("\nSheet 1 Statistics:")
    print(sheet1_df.describe())  # Describe will give basic statistics

    print("\nSheet 2 Statistics:")
    print(sheet2_df.describe())

    # Example Analysis 3: Merge both sheets on a common column (if any exists)
    if "ID" in common_columns:  # Assuming both sheets have a common "ID" column
        merged_data = pd.merge(sheet1_df, sheet2_df, on="ID", how="outer")
        print("\nMerged Data (on 'ID'):")
        print(merged_data.head())

# Example usage:
if __name__ == "__main__":
    file_path = "test.xlsx"  # Path to your Excel file
    sheet1_name = "Sheet1"  # Name of the first sheet
    sheet2_name = "Sheet2"  # Name of the second sheet

    # Read data from the sheets
    sheet1_df, sheet2_df = read_excel_data(file_path, sheet1_name, sheet2_name)
    
    # Perform analysis on the read data
    analyze_data(sheet1_df, sheet2_df)
