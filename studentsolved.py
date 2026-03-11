class Student:
    def __init__(self, name, student_id, phone):
        # ატრიბუტები (მონაცემები)
        self.name = name
        self.student_id = student_id
        self.phone = phone
        self.grades = []
        self.attendance = 0

    # მეთოდი 1: ნიშნის დამატება
    def add_grade(self, score):
        if 0 <= score <= 100:
            self.grades.append(score)
        else:
            print("შეცდომა: ქულა უნდა იყოს 0-დან 100-მდე!")

    # მეთოდი 2: საშუალო ქულის გამოთვლა
    def calculate_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    # მეთოდი 3: დასწრების აღრიცხვა
    def mark_present(self):
        self.attendance += 1

    # მეთოდი 4: სტიპენდიის შემოწმება (ლოგიკა)
    def gets_scholarship(self):
        return self.calculate_average() > 90

    # სპეციალური მეთოდი ინფორმაციის ლამაზად დასაბეჭდად
    def __str__(self):
        avg = self.calculate_average()
        status = "სტიპენდიანტი" if self.gets_scholarship() else "არა-სტიპენდიანტი"
        return (f"სტუდენტი: {self.name} (ID: {self.student_id})\n"
                f"ტელეფონი: {self.phone}\n"
                f"საშუალო ქულა: {avg:.1f}\n"
                f"დასწრება: {self.attendance} დღე\n"
                f"სტატუსი: {status}")

# --- ტესტირების ნაწილი ---

print("=== სტუდენტების მართვის სისტემის ტესტირება ===\n")

# 1. ობიექტის შექმნა
student1 = Student("გიორგი ბერიძე", "S001", "599-11-22-33")
student2 = Student("ელენე კაპანაძე", "S002", "555-44-55-66")

# 2. მოქმედებების სიმულაცია გიორგისთვის
student1.add_grade(95)
student1.add_grade(88)
student1.add_grade(98)
for _ in range(5): student1.mark_present() # 5 დღე დასწრება

# 3. მოქმედებების სიმულაცია ელენესთვის
student2.add_grade(80)
student2.add_grade(85)
for _ in range(3): student2.mark_present() # 3 დღე დასწრება

# 4. შედეგების გამოტანა
print(student1)
print("-" * 30)
print(student2)

