import pickle
import os

# File to store learned names and their genders
PICKLE_FILE = 'gender_data.pkl'

def load_data():
    """Load name-gender data from a pickle file or create an empty dictionary."""
    if os.path.exists(PICKLE_FILE):
        with open(PICKLE_FILE, 'rb') as f:
            return pickle.load(f)
    return {}

def save_data(data):
    """Save name-gender data back to the pickle file."""
    with open(PICKLE_FILE, 'wb') as f:
        pickle.dump(data, f)

def classify_gender(name):
    """Classify gender based on the last character of the name."""
    name = name.lower()
    
    if name.endswith(('a', 'e', 'i')):
        return 'feminine'
    elif name.endswith(('o', 'n', 'r')):
        return 'masculine'
    else:
        return 'in-between'

def main():
    # Load existing data or create new if none exists
    name_gender_data = load_data()

    while True:
        choice = input("Choose an action: 'train' to enter name and gender, 'predict' to predict gender, or 'exit' to quit: ").strip().lower()
        
        if choice == 'exit':
            break
        
        if choice == 'train':
            # Train the program with name and gender
            name = input("Enter a name: ").strip()
            gender = input("Enter the gender (feminine/masculine/in-between): ").strip().lower()
            name_gender_data[name.lower()] = gender
            save_data(name_gender_data)
            print(f"Saved '{name}' as '{gender}'.")
        
        elif choice == 'predict':
            # Predict the gender for a given name
            name = input("Enter a name to predict its gender: ").strip()
            name_lower = name.lower()
            
            # Check if the name exists in the pickle file
            if name_lower in name_gender_data:
                print(f"The name '{name}' is predicted to be: {name_gender_data[name_lower]}")
            else:
                # Classify gender based on basic logic
                predicted_gender = classify_gender(name)
                print(f"The name '{name}' is predicted to be: {predicted_gender}")
                
                # Ask user for confirmation
                correct = input("Is this correct? (yes/no): ").strip().lower()
                
                if correct == 'no':
                    correct_gender = input("What is the correct gender (feminine/masculine/in-between)?: ").strip().lower()
                    name_gender_data[name_lower] = correct_gender
                    save_data(name_gender_data)
                    print(f"Learned that '{name}' is '{correct_gender}'.")
                else:
                    # If the prediction is correct, save it to the data
                    name_gender_data[name_lower] = predicted_gender
                    save_data(name_gender_data)
        
        # Ask if the user wants to continue or exit
        continue_choice = input("Do you want to enter another name or exit? (continue/exit): ").strip().lower()
        if continue_choice == 'exit':
            break

    print("Exiting program. Goodbye!")

if __name__ == "__main__":
    main()
