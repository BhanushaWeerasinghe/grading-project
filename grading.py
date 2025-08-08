# grading.py

def get_grade(marks):
    if marks >= 75:
        return "A"
    elif marks >= 65:
        return "B"
    elif marks >= 55:
        return "C"
    elif marks >= 35:
        return "S"
    else:
        return "F"

def main():
    while True:
        raw = input("Enter marks (0-100): ").strip()
        try:
            marks = int(raw)
        except ValueError:
            print("Error: Please enter a number.")
            continue

        if marks < 0 or marks > 100:
            print("Error: Marks must be between 0 and 100.")
            continue

        print("Grade:", get_grade(marks))
        break

if __name__ == "__main__":
    main()