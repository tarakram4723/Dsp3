import os
import pickle

# Define the filename for the pickle file
pickle_file = "data.pkl"

# Function to load data from the pickle file
def load_data(pickle_file):
    if os.path.exists(pickle_file):
        with open(pickle_file, "rb") as file:
            return pickle.load(file)
    return {}

# Function to save data to the pickle file
def save_data(data, pickle_file):
    with open(pickle_file, "wb") as file:
        pickle.dump(data, file)

# Main function to execute the logic
def main():
    # Load existing data
    data = load_data(pickle_file)

    # Get input from the user
    user_input = input("Enter a name to check: ").strip().lower()

    # Check if the user input is present in the data
    if user_input in data:
        print(f"{user_input} found: {data[user_input]}")
    else:
        print(f"{user_input} not found.")

if __name__ == "__main__":
    main()
