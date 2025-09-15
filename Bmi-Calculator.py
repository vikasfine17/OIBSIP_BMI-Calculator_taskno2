def calculate_bmi(weight, height):
    return weight / (height ** 2)

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    if 18.5 <= bmi < 25:
        return "Normal weight"
    if 25 <= bmi < 30:
        return "Overweight"
    return "Obese"

def main():
    while True:
        try:
            weight = float(input("What's your weight in kg? (or 0 to quit): "))
            if not weight:
                break
            height = float(input("And your height in meters?: "))
            if weight <= 0 or height <= 0:
                print("Please enter positive numbers for weight and height.")
                continue
            bmi = calculate_bmi(weight, height)
            category = get_bmi_category(bmi)
            print(f"\nYour BMI is {bmi:.2f}, which is considered {category}.\n")
        except ValueError:
            print("Looks like that wasn't a number. Please enter your weight and height using numbers.\n")

if __name__ == "__main__":
    main()