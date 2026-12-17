import pandas as pd
import sys

# Define file paths
input_file = '/workspace/korean-english-1m/test.csv'
output_file = '/workspace/korean-english-1m/patensts.csv'
code_filter = '563'
code_column = 'code' # Assuming the code column is named 'code'

try:
    # Read the CSV file
    df = pd.read_csv(input_file)

    # Check if the code column exists
    if code_column not in df.columns:
        print(f"Error: Column '{code_column}' not found in {input_file}. Available columns are: {list(df.columns)}")
        sys.exit(1)

    # Filter the DataFrame
    # Assuming the code column contains string data
    filtered_df = df[df[code_column].astype(str) == code_filter]

    # Save the filtered DataFrame to the new CSV file
    filtered_df.to_csv(output_file, index=False)

    print(f"Successfully filtered {filtered_df.shape[0]} rows matching code '{code_filter}' from '{input_file}' and saved them to '{output_file}'.")

except FileNotFoundError:
    print(f"Error: The file {input_file} was not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")