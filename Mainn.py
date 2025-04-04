
import utils.http_session
import utils.transport
import utils.session
import csv
import os

def convert_score_to_grade(score):
    """Convert numeric score to letter grade."""
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'


def add_grades():
    try:
        num_students = int(input("Enter number of students to add: "))
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return

    file_exists = os.path.exists('GMS.csv')

    with open('GMS.csv', mode='a', newline='') as file:
        writer = csv.writer(file)

        # Write header if file is new or empty
        if not file_exists or os.path.getsize('GMS.csv') == 0:
            writer.writerow(['ID', 'Name', 'Python', 'Java', 'C#'])

        for i in range(num_students):
            print(f"\n--- Enter data for Student {i + 1} ---")

            student_id = input("Enter Student ID: ").strip()
            name = input("Enter Name: ").strip()
            Python = input("Enter Python's score: ")
            Java = input("Enter Java's score: ")
            CSharp = input("Enter C#'s score: ")

            try:
                # Convert scores to float
                Python_score = float(Python)
                Java_score = float(Java)
                CSharp_score = float(CSharp)

                # Write the student's data
                writer.writerow(['ID', student_id, '| NAME ', name, '| PYTHON', Python_score, '| JAVA', Java_score, '| C#', CSharp_score])
                print("Student added successfully!")

            except ValueError:
                print("Invalid score. Please enter numeric values. This student was skipped.")


def compute_gpa():
    file_path = 'GMS.csv'
    
    if not os.path.exists(file_path):
        print("No grades found to compute GPA.")
        return
    
    student_id = input("Enter Student ID to compute GPA: ").strip()
    
    # Grade point scale
    grade_scale = {
        'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'F': 0.0
    }
    
    try:
        with open(file_path, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header

            for row in reader:
                # Check if the student ID matches
                if len(row) > 1 and row[1] == student_id:
                    # Extract scores from the formatted row
                    Python_score = float(row[5])
                    Java_score = float(row[7])
                    CSharp_score = float(row[9])
                    
                    Python_grade = convert_score_to_grade(Python_score)
                    Java_grade = convert_score_to_grade(Java_score)
                    CSharp_grade = convert_score_to_grade(CSharp_score)
                    
                    # Calculate GPA
                    total_grade_points = (
                        grade_scale[Python_grade] + 
                        grade_scale[Java_grade] + 
                        grade_scale[CSharp_grade]
                    )
                    gpa = total_grade_points / 3
                    
                    print(f"\nGPA for Student ID {student_id}: {gpa:.2f}")
                    print(f"Grades - Python: {Python_grade}, Java: {Java_grade}, C#: {CSharp_grade}")
                    return
            
            print(f"Student ID {student_id} not found. Please check if the ID exists.")

    except Exception as e:
        print(f"An error occurred: {e}")

def view_grades():
    if not os.path.exists('GMS.csv'):
        print("No grades available to display.")
        return
    
    print("\nGrade Report:")
    with open('GMS.csv', mode='r', newline='') as file:
        reader = csv.reader(file)
        for row in reader:
            print(" ".join(row))

def search_grades():
    if not os.path.exists('GMS.csv'):
        print("No grades available to search.")
        return
    
    search_id = input("Enter Student ID to search: ").strip()
    found = False
    
    with open('GMS.csv', mode='r', newline='') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        print("\nSearch Results:")
        for row in reader:
            if len(row) > 1 and row[1] == search_id:
                print(" ".join(row))
                found = True
    
    if not found:
        print("No matching records found.")

def delete_grade():
    if not os.path.exists('GMS.csv'):
        print("No grades available to delete.")
        return
    
    student_id = input("Enter Student ID to delete: ").strip()
    rows = []
    deleted = False
    
    with open('GMS.csv', mode='r', newline='') as file:
        reader = csv.reader(file)
        headers = next(reader, None)
        rows.append(headers)
        for row in reader:
            if len(row) > 1 and row[1] != student_id:
                rows.append(row)
            else:
                deleted = True
    
    with open('GMS.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(rows)
    
    if deleted:
        print("Record deleted successfully.")
    else:
        print("Student ID not found.")

def main():
    while True:
        print("\nWelcome to Grade Management System")
        print("1. Add Student Grades")
        print("2. Compute GPA by Student ID")
        print("3. View Grade Report")
        print("4. Search Grades by ID")
        print("5. Delete Student Grades")
        print("6. Exit")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            add_grades()
        elif choice == '2':
            compute_gpa()
        elif choice == '3':
            view_grades()
        elif choice == '4':
            search_grades()
        elif choice == '5':
            delete_grade()
        elif choice == '6':
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()