class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def show_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Course: {self.course}")

    def change_course(self, new_course):
        self.course = new_course


class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False

    def mark_done(self):
        self.completed = True


class Event:
    def __init__(self, title, date):
        self.title = title
        self.date = date

    def show(self):
        print(f"Event: {self.title}, Date: {self.date}")


if __name__ == "__main__":
    student_one = Student("Anna", 19, 1)
    student_two = Student("Bohdan", 21, 3)

    student_one.show_info()
    student_two.show_info()

    student_one.change_course(2)
    print("After changing the course:")
    student_one.show_info()

    tasks = [
        Task("Learn classes"),
        Task("Solve homework"),
        Task("Repeat methods"),
    ]

    tasks[0].mark_done()

    for task in tasks:
        status = "Done" if task.completed else "Not done"
        print(f"Task: {task.title}, Status: {status}")

    event = Event("OOP lesson", "2026-12-10")
    event.show()
