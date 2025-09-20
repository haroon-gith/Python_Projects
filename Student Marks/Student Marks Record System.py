# Importing the json module to save/load data to/from a JSON file
import json

# 👨‍🎓 Class to manage student records
class Student_Record:
    
    # Constructor to initialize an empty list to store students
    def __init__(self):
        self.students = []

    # Method to add a new student's information to the list
    def student_info(self, Name, FName, RollNo, Marks):
        student = {
            "Name": Name,
            "FName": FName,
            "Roll No": RollNo,
            "Marks": Marks
        }
        self.students.append(student)  # Append student dictionary to the list

    # Method to display all students' data
    def show_students(self):
        if not self.students:  # Check if list is empty
            print("❌ No student data available.")
            return

        print("\n All Students Data:")
        for idx, student in enumerate(self.students, start=1):  # Loop through student list
            print(f"\n📄 Student {idx}:")
            for key, value in student.items():  # Print each key-value pair
                print(f"{key}: {value}")

    # Method to save student data to a JSON file
    def save_to_file(self, filename="students.json"):
        with open(filename, "w") as f:
            json.dump(self.students, f)  # Dump list to file
        print("✅ Data saved to file.")

    # Method to load student data from a file (if it exists)
    def load_from_file(self, filename="students.json"):
        try:
            with open(filename, "r") as f:
                self.students = json.load(f)  # Load list from file
            print("📁 Previous data loaded successfully.")
        except FileNotFoundError:
            print("⚠️ No previous data found. Starting fresh.")
            self.students = []

# 🔧 Create an object of Student_Record class
obj = Student_Record()

# 📂 Load data from file if it already exists
obj.load_from_file()

# 📘 Main loop to interact with user
while True:
    choice = input("\nWhat do you want to do? [add/show/exit]___").lower()

    if choice == "add":
        # Take input from user
        Name = input("Enter Name: ")
        FName = input("Enter Father's Name: ")
        RollNo = input("Enter Roll No: ")
        Marks = input("Enter Marks: ")

        # Add and save the data
        obj.student_info(Name, FName, RollNo, Marks)
        obj.save_to_file()

    elif choice == "show":
        # Show all stored students
        obj.show_students()

    elif choice == "exit":
        print("👋 Goodbye!")
        break

    else:
        print("❌ Invalid option. Please choose [add/show/exit].")

# 🎉 Just a fun line of emojis after student section
print("😀 😁 😂 🤔 😎,\n")

# -------------------------------------------------------------
# 📊 Percentage Calculator Class
class Percentage():

    # Method to calculate and print percentage and grade
    def find_percentage(self, x, y):
        percentage = (y * 100) / x
        print(f"✅ Your percentage is: {percentage:.2f}%")

        # 🧮 Grade Calculation Based on Percentage
        if percentage >= 80:
            print("🎓 Your Grade is A+")
        elif percentage >= 70:
            print("🎓 Your Grade is B+")
        elif percentage >= 60:
            print("🎓 Your Grade is B")
        elif percentage >= 50:
            print("🎓 Your Grade is C")
        else:
            print("🎓 Your Grade is E")

# 🎯 Loop for percentage calculator section
while True:
    user = input("🔁 Do you want to calculate your percentage and grade? (y/n): ").lower()

    if user == "y":
        try:
            # 📥 Input from user
            total_marks = int(input("📘 Enter your Total Marks: "))
            obtained_marks = int(input("📗 Enter your Obtained Marks: "))

            # 🚨 Input validation
            if obtained_marks > total_marks or total_marks <= 0 or obtained_marks < 0:
                print("❌ Invalid input. Make sure total > obtained ≥ 0.")
                continue

            # 📈 Create object and call method
            obj = Percentage()
            obj.find_percentage(total_marks, obtained_marks)

        except ValueError:
            print("❌ Please enter valid integer values.")

    elif user == "n":
        print("👋 Exiting the program. Goodbye!")
        break
    else:
        print("❗ Please enter only 'y' or 'n'.")
