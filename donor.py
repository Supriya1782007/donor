def check_eligibility(age, weight):
    if 18 <= age <= 65 and weight >= 50:
        return "Eligible"
    else:
        return "Not Eligible"


if __name__ == "__main__":
    age = int(input("Enter age: "))
    weight = float(input("Enter weight in kg: "))

    result = check_eligibility(age, weight)
    print("Donation eligibility:", result)