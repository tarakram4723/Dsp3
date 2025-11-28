import os
import pickle

def categorize_name(name):
    male_endings = ('y', 'r', 'n', 's', 'k', 't', 'h', 'm')
    female_endings = ('a', 'e', 'i', 'o')

    name_lower = name.lower()

    if name_lower.endswith(female_endings):
        return "name sounds f."
    elif name_lower.endswith(male_endings):
        return "name sounds m."
    else:
        return "name neutral."

def save_results(results, filename='name_result.pkl'):
    with open(filename, 'wb') as f:
        pickle.dump(results, f)

def load_results(filename='name_result.pkl'):
    if os.path.exists(filename):
        with open(filename, 'rb') as f:
            return pickle.load(f)
    return {}

results = load_results()
print(results)
while True:
    user_input = input("Enter a name or exit(q): ")
    if user_input.lower() == 'q':
        break

    result = categorize_name(user_input)
    results[user_input] = result
    print(result)


# Save results to a file when done
save_results(results)
print("Results saved.")
