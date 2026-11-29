import csv
import os

FILE_NAME = "records.csv"


def get_valid_number(prompt, min_val, max_val, is_int=False):
    """Safely reads and validates numeric input within a specified range."""
    while True:
        raw_input = input(prompt).strip()
        try:
            value = int(raw_input) if is_int else float(raw_input)
            if value < min_val or value > max_val:
                print(f"  Error: Enter a value between {min_val} and {max_val}.")
            else:
                return value
        except ValueError:
            print("  Error: Invalid input. Please enter a valid number.")


def calculate_sgpa():
    """Collects subject credits and grade points in a list and computes SGPA."""
    print("\n--- SGPA Calculator ---")
    num_subjects = get_valid_number("How many subjects do you have? ", 1, 15, is_int=True)

    subjects = []
    for i in range(1, num_subjects + 1):
        print(f"Subject {i}")
        credits = get_valid_number("  Enter subject credits: ", 0.5, 20)
        grade_point = get_valid_number("  Enter grade point (0 to 10): ", 0, 10)
        subjects.append({"subject_no": i, "credits": credits, "grade_point": grade_point})

    total_credits = sum(item["credits"] for item in subjects)
    weighted_points = sum(item["credits"] * item["grade_point"] for item in subjects)

    sgpa = round(weighted_points / total_credits, 2)
    print(f"\nYour SGPA is: {sgpa:.2f}")
    return sgpa, total_credits


def calculate_cgpa():
    """Updates CGPA using previous CGPA/credits and latest semester SGPA/credits."""
    print("\n--- CGPA Calculator ---")
    prev_cgpa = get_valid_number("Enter your previous CGPA (0 to 10): ", 0, 10)
    prev_credits = get_valid_number("Enter total credits completed before this semester: ", 1, 250)
    latest_sgpa = get_valid_number("Enter your latest semester SGPA (0 to 10): ", 0, 10)
    latest_credits = get_valid_number("Enter credits in your latest semester: ", 1, 50)

    total_points = (prev_cgpa * prev_credits) + (latest_sgpa * latest_credits)
    total_credits = prev_credits + latest_credits

    updated_cgpa = round(total_points / total_credits, 2)
    print(f"\nYour updated CGPA is: {updated_cgpa:.2f}")
    return updated_cgpa, total_credits


def target_cgpa_planner():
    """Calculates required next-semester SGPA and checks feasibility on a 10-point scale."""
    print("\n--- Target CGPA Planner ---")
    current_cgpa = get_valid_number("Enter your current CGPA (0 to 10): ", 0, 10)
    completed_credits = get_valid_number("Enter credits completed so far: ", 1, 250)
    target_cgpa = get_valid_number("Enter your target CGPA (0 to 10): ", 0, 10)
    next_credits = get_valid_number("Enter credits in your next semester: ", 1, 50)

    required_points = (target_cgpa * (completed_credits + next_credits)) - (current_cgpa * completed_credits)
    required_sgpa = round(required_points / next_credits, 2)

    print(f"\nYou need an SGPA of: {required_sgpa:.2f}")
    if required_sgpa > 10:
        print("Your target is NOT possible in one semester (exceeds 10.00 scale).")
        status = "Not Possible"
    elif required_sgpa <= 0:
        print("You have already achieved your target CGPA!")
        status = "Already Achieved"
    else:
        print("Your target is possible if you achieve this SGPA.")
        status = "Possible"

    return required_sgpa, status


def save_record(calc_type, details, result):
    """Appends a calculation record to records.csv."""
    file_exists = os.path.exists(FILE_NAME)
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Calculation Type", "Details", "Result"])
        writer.writerow([calc_type, details, result])


def view_history():
    """Reads and displays saved calculation records from records.csv."""
    print("\n--- Saved Calculation History ---")
    if not os.path.exists(FILE_NAME):
        print("No saved records found yet.")
        return

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("No saved records found yet.")
        return

    print(f"{rows[0][0]:<18} | {rows[0][1]:<32} | {rows[0][2]}")
    print("-" * 72)
    for row in rows[1:]:
        print(f"{row[0]:<18} | {row[1]:<32} | {row[2]}")


def main():
    while True:
        print("\n==============================")
        print("          GRADEPILOT          ")
        print("==============================")
        print("1. Calculate SGPA")
        print("2. Calculate CGPA")
        print("3. Find required SGPA for a target")
        print("4. View saved calculation history")
        print("5. Exit")
        print("==============================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            sgpa, credits = calculate_sgpa()
            save_record("SGPA", f"Total Credits: {credits}", f"SGPA: {sgpa:.2f}")
        elif choice == "2":
            cgpa, total_credits = calculate_cgpa()
            save_record("CGPA", f"Cumulative Credits: {total_credits}", f"Updated CGPA: {cgpa:.2f}")
        elif choice == "3":
            req_sgpa, status = target_cgpa_planner()
            save_record("Target Plan", f"Status: {status}", f"Required SGPA: {req_sgpa:.2f}")
        elif choice == "4":
            view_history()
        elif choice == "5":
            print("Thank you for using GradePilot. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
