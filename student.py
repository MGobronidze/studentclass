class Student:
    # The Constructor: This sets up the initial data for each student
    def __init__(self, name, student_id, grades=None):
        self.name = name
        self.student_id = student_id
        self.grades = grades if grades else []

    # Instance Method: Adds a new grade to the list
    def add_grade(self, score):
        if 0 <= score <= 100:
            self.grades.append(score)
            print(f"Added {score} to {self.name}'s record.")
        else:
            print("Invalid score! Please enter a value between 0 and 100.")

    # Instance Method: Calculates the average grade
    def calculate_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    # Instance Method: Returns a status based on performance
    def get_status(self):
        average = self.calculate_average()
        if average >= 70:
            return "Passing"
        return "Needs Improvement"

    # Special Method: Defines how the object looks when printed
    def __str__(self):
        return f"Student: {self.name} (ID: {self.student_id}) - Status: {self.get_status()}"
# 1. Create (instantiate) two different students
student1 = Student("Alice", "S101")
student2 = Student("Bob", "S102")

# 2. Use the methods
student1.add_grade(85)
student1.add_grade(92)
student2.add_grade(55)

# 3. Access data and display results
print(student1)
print(f"{student1.name}'s Average: {student1.calculate_average()}%")

print("---")

print(student2)
print(f"{student2.name}'s Average: {student2.calculate_average()}%")