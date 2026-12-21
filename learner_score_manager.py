# Learner Score Manager
# Collects three learners' scores, displays their results, and calculates the class average.

def get_result(score):
    """Return the learner's result based on their score."""
    if score >= 50:
        return "Pass"
    return "Needs improvement"


# Lists used to store learner names and scores.
learner_names = []
learner_scores = []

print("LEARNER SCORE MANAGER")
print("---------------------")

# Collect details for three learners.
for learner_number in range(1, 4):
    name = input(f"Enter the name of learner {learner_number}: ").strip()

    # Ensure that the learner's name is not empty.
    while not name:
        print("Name cannot be empty. Please try again.")
        name = input(f"Enter the name of learner {learner_number}: ").strip()

    # Accept only numeric scores from 0 to 100.
    while True:
        score_input = input(f"Enter {name}'s score (0-100): ").strip()

        try:
            score = float(score_input)
            if 0 <= score <= 100:
                break
            print("Invalid score. Enter a score between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a numeric score.")

    learner_names.append(name)
    learner_scores.append(score)

# Display each learner's name, score, and result.
print("\nLEARNER RESULTS")
print("-" * 55)
print(f"{'Learner':<25}{'Score':<12}{'Result'}")
print("-" * 55)

for index in range(len(learner_names)):
    result = get_result(learner_scores[index])
    print(f"{learner_names[index]:<25}{learner_scores[index]:<12g}{result}")

# Calculate and display the class average.
class_average = sum(learner_scores) / len(learner_scores)

# Classify the class average.
if class_average >= 50:
    class_result = "Pass"
else:
    class_result = "Needs improvement"

print("-" * 55)
print(f"{'Class average:':<25}{class_average:.2f}")
print(f"{'Class average result:':<25}{class_result}")
