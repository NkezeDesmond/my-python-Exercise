def  get_letter_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'
def add_student_grade(Gradebook):
    name = input("Enter student's name: ")
    grades = []
    while True:
        grade = input(f"Enter grade for {name} (or 'done' to finish): ")
        if grade.lower() == 'done':
            break
        try:
            grades.append(float(grade))
        except ValueError:
            print("Please enter a valid number.")
    
    if grades:
        average = sum(grades) / len(grades)
        letter_grade = get_letter_grade(average)
        Gradebook[name] = {'grades': grades, 'average': average, 'letter_grade': letter_grade}
    else:
        print("No grades entered for the student.")
        
def display_gradebook(Gradebook):
    if not Gradebook:
        print("Gradebook is empty.")
        return
    
    for name, info in Gradebook.items():
        grades = ', '.join(map(str, info['grades']))
        print(f"Student: {name}, Grades: [{grades}], Average: {info['average']:.2f}, Letter Grade: {info['letter_grade']}")
def class_grade(Gradebook):
    if not Gradebook:
        print("Gradebook is empty.")
        return
    
    total_average = sum(info['average'] for info in Gradebook.values()) / len(Gradebook)
    letter_grade = get_letter_grade(total_average)
    print(f"Class Average: {total_average:.2f}, Class Letter Grade: {letter_grade}")
    class_avg =sum(total_grade['average'] for total_grade in Gradebook.values()) / len(Gradebook)
    highest_grade = max(Gradebook.items(), key=lambda x: x[1]['average'])
    lowest_grade = min(Gradebook.items(), key=lambda x: x[1]['average'])
    print(f"Highest Grade: {highest_grade[0]} with average {highest_grade[1]['average']:.2f}")
    print(f"Lowest Grade: {lowest_grade[0]} with average {lowest_grade[1]['average']:.2f}")
def main():
    Gradebook = {}
    while True:
        print("\nGradebook:")
        print("1. Add Student Grade")
        print("2. Display Gradebook")
        print("3. Class Grade")
        print("4. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            add_student_grade(Gradebook)
        elif choice == '2':
            display_gradebook(Gradebook)
        elif choice == '3':
            class_grade(Gradebook)
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice, please try again.")
if __name__ == "__main__":
    main()
    