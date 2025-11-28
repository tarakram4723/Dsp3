import pickle

class GenderDetector:
    def __init__(self):
        """Initialize the GenderDetector by loading existing data."""
        self.name_gender_dict = self.load_data()

    def load_data(self):
        """Load name-gender data from a pickle file."""
        try:
            with open('gender_data.pkl', 'rb') as f:
                return pickle.load(f)
        except (FileNotFoundError, EOFError):
            return {}

    def save_data(self):
        """Save name-gender data to a pickle file."""
        with open('gender_data.pkl', 'wb') as f:
            pickle.dump(self.name_gender_dict, f)

    def add_name(self, name, gender):
        """Add a new name and its gender to the dictionary and save it."""
        self.name_gender_dict[name.lower()] = gender
        self.save_data()

    def predict_gender(self, name):
        """Predict the gender based on the name or logic if unknown."""
        name = name.lower()
        return self.name_gender_dict.get(name, 
               "female" if name[-1] in 'aeiou' else "male")

def main():
    detector = GenderDetector()

    # Predefined names for initial data
    sample_data = {
        "John": "male",
        "Mary": "female",
        "Alex": "male",
        "Jessica": "female",
        "Anna": "female",
        "David": "male",
        "Olivia": "female"
    }

    # Populate initial data
    for name, gender in sample_data.items():
        detector.add_name(name, gender)

    while True:
        name = input("Enter a name to predict gender (or 'exit' to quit): ").strip()
        if name.lower() == 'exit':
            break

        predicted_gender = detector.predict_gender(name)
        print(f"The predicted gender for '{name}' is: {predicted_gender}")

        if predicted_gender == "unknown":
            gender = input(f"Gender for '{name}' is unknown. Enter gender (male/female): ").strip().lower()
            if gender in ["male", "female"]:
                detector.add_name(name, gender)
                print(f"Added '{name}' with gender '{gender}' to the database.")
            else:
                print("Invalid gender input. Please enter 'male' or 'female'.")

if __name__ == "__main__":
    main()
