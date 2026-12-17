from datasets import load_dataset
import json

try:
    # Load the dataset
    dataset = load_dataset("MathArena/aime_2026")

    # Check if 'train' split exists
    if 'train' not in dataset:
        print("Error: 'train' split not found. Available splits:", dataset.keys())
        exit()

    train_data = dataset['train']

    # Get the first example
    first_example = train_data[0]

    print("--- Dataset Keys ---")
    # Print all keys in the first example to help identify the question column
    print(list(first_example.keys()))
    print("\n--- First Example Data ---")
    print(first_example)

except Exception as e:
    print(f"An error occurred while loading or accessing the dataset: {e}")