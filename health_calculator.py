import random

NONE = 1.20
LIGHT = 1.37
MOD = 1.55
HIGH = 1.725


def get_valid_float(prompt, min_val=1.0):
    while True:
        try:
            value = float(input(prompt))
            if value >= min_val:
                return value
            print(f"Please enter a number greater than or equal to {min_val}.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_valid_int(prompt, min_val=0, max_val=120):
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"Please enter a whole number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_user_data():
    print("=== Health & Nutrition Calculator ===")
    print("Metric = kg and cm. Imperial = lbs and inches.")

    while True:
        units = input("Metric or Imperial: ").strip().lower()
        if units in ("metric", "imperial"):
            break
        print("Invalid choice. Please type 'Metric' or 'Imperial'.")

    weight = get_valid_float("Please enter your weight: ")
    height = get_valid_float("Please enter your height: ")
    age = get_valid_int("Please enter your age: ", 10, 120)

    if units == "imperial":
        weight = weight / 2.205
        height = height * 2.54

    return weight, height, age


def calculate_bmr(weight, height, age):
    while True:
        gender = input("Female or Male? ").strip().lower()
        if gender == "male":
            return round((weight * 10) + (height * 6.25) - (age * 5) + 5)
        elif gender == "female":
            return round((weight * 10) + (height * 6.25) - (age * 5) - 161)
        print("Invalid gender. Please enter 'Male' or 'Female'.")


def calculate_activity(bmr):
    print("\nActivity Levels:")
    print("None = no physical activity")
    print("Light = 2-3 days of light activity")
    print("Mod = 3-5 days of moderate activity")
    print("High = 5-7 days of high activity")

    multipliers = {"none": NONE, "light": LIGHT, "mod": MOD, "high": HIGH}

    while True:
        activity = input("Please enter your activity level: ").strip().lower()
        if activity in multipliers:
            return round(bmr * multipliers[activity])
        print("Invalid activity level. Choose None, Light, Mod, or High.")


def calculate_goal_and_calories(tdee):
    print("\nGoals:")
    print("WL = Weight loss")
    print("MW = Maintain weight")
    print("MG = Muscle gain")

    while True:
        goal = input("Please enter your goal: ").strip().lower()
        if goal in ("wl", "mw", "mg"):
            break
        print("Invalid goal. Choose WL, MW, or MG.")

    if goal == "wl":
        percentage = get_valid_int("Enter calorie deficit percentage (e.g., 15 or 20): ", 5, 40)
        calorie_goal = tdee * (1 - percentage / 100)
    elif goal == "mg":
        percentage = get_valid_int("Enter calorie surplus percentage (e.g., 10 or 15): ", 5, 30)
        calorie_goal = tdee * (1 + percentage / 100)
    else:
        calorie_goal = tdee

    return goal, round(calorie_goal)


def calculate_macros(calories, goal):
    ratios = {
        "wl": (0.40, 0.30, 0.30),
        "mw": (0.30, 0.30, 0.40),
        "mg": (0.25, 0.25, 0.50),
    }
    protein_pct, fat_pct, carb_pct = ratios[goal]

    protein = round((calories * protein_pct) / 4)
    fat = round((calories * fat_pct) / 9)
    carbs = round((calories * carb_pct) / 4)

    return protein, fat, carbs


def read_meals(filename="meals.txt"):
    meals = {}
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                data = [item.strip() for item in line.strip().split(",")]
                if len(data) >= 2 and data[0].isdigit():
                    cal_tier = int(data[0])
                    meals.setdefault(cal_tier, []).append(data[1:])
    except FileNotFoundError:
        print(f"\nError: {filename} was not found in your project folder.")
    return meals


def show_meals(meals, calories):
    answer = input("\nDo you want meal inspiration? Enter 1 for yes or 2 for no: ").strip()

    if answer != "1":
        print("BYE!!")
        return

    if not meals:
        print("No meal data loaded.")
        return

    # Clamp target between 1000 and 3500, rounded to nearest 100
    target = max(1000, min(3500, round(calories, -2)))

    while True:
        print(f"\n=== Meal Plan (~{target} kcal) ===")
        options = meals.get(target, [])

        if not options:
            print("Sorry - there are no meal ideas for this calorie range.")
            break

        chosen_plan = random.choice(options)
        for item in chosen_plan:
            print(f"- {item}")

        if len(options) > 1:
            again = input("\nWant a different meal option for this calorie target? (y/n): ").strip().lower()
            if again != "y":
                print("BYE!!")
                break
        else:
            break


def main():
    weight, height, age = get_user_data()
    bmr = calculate_bmr(weight, height, age)
    tdee = calculate_activity(bmr)
    goal, calorie_goal = calculate_goal_and_calories(tdee)
    protein, fat, carbs = calculate_macros(calorie_goal, goal)

    print("\n==============================")
    print("YOUR RESULTS")
    print("==============================")
    print(f"BMR: {bmr} calories/day")
    print(f"Maintenance Calories: {tdee} calories/day")
    print(f"Target Daily Calories: {calorie_goal} calories/day")
    print(f"Protein: {protein}g | Fat: {fat}g | Carbs: {carbs}g")

    meals = read_meals()
    show_meals(meals, calorie_goal)


if __name__ == "__main__":
    main()
