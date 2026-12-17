from datasets import load_dataset
import pandas as pd
import os

def create_aime_csv():
    """Loads AIME 2026 dataset and saves a CSV containing only problem index and text."""

    dataset_name = "MathArena/aime_2026"
    output_filename = "AIME2026.csv"

    print(f"Loading dataset: {dataset_name}...")
    try:
        # Load the dataset
        dataset = load_dataset(dataset_name)

        # Check if 'train' split exists
        if 'train' not in dataset:
            print(f"Error: 'train' split not found. Available splits: {list(dataset.keys())}")
            return

        train_data = dataset['train']

        print("Converting to pandas DataFrame and selecting columns...")
        # Convert to DataFrame and select required columns, excluding 'answer'
        df = train_data.to_pandas()

        # Ensure required columns exist before selection
        required_columns = ['problem_idx', 'problem']
        if not all(col in df.columns for col in required_columns):
            print(f"Error: DataFrame must contain columns {required_columns}, but found {list(df.columns)}.")
            return

        df_filtered = df[['problem_idx', 'problem']]

        # Save to CSV
        df_filtered.to_csv(output_filename, index=False)

        print(f"\n✅ Success! The file {output_filename} has been created in {os.getcwd()} containing problem data without answers.")
        print(f"The total number of records saved is: {len(df_filtered)}")

    except Exception as e:
        print(f"An error occurred during the CSV creation process: {e}")

if __name__ == "__main__":
    create_aime_csv()