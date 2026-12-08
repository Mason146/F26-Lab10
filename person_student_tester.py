# Purpose: Test the Person and Student classes

from person import Person
from student import Student

def print_details(person):
    person.display_info()

# Polymorphism allows the same function to work with different types of objects
# In this example, print_details() accepts both Person and Student objects and calls display_info()
# The output is different depending on the object passed because Student overrides the display_info() method from Person

def main():
    # Create Person
    person1 = Person("Alice", 40)

    # Create Student
    student1 = Student("Bob", 20, "S12345")

    # Test Person
    print_details(person1)

    # Test Student
    print_details(student1)

if __name__ == "__main__":
    main()