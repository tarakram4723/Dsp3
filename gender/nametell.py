# Function to analyze the name
def analyze_name(name):
    # Name Analysis
    name_length = len(name)
    first_letter = name[0]
    last_letter = name[-1]
    vowels = 'AEIOUaeiou'
    vowel_count = sum(1 for letter in name if letter in vowels)
    
    # Output analysis
    print(f"Hello {name}, here is the analysis of your name:")
    print(f"1. Your name has {name_length} characters.")
    print(f"2. The first letter of your name is '{first_letter}'.")
    print(f"3. The last letter of your name is '{last_letter}'.")
    print(f"4. Your name contains {vowel_count} vowels.")
    
# Input from the user
user_name = input("Please enter your name: ")
analyze_name(user_name)

# Tell the user their name
print(f"And by the way, your name is {user_name}!")
