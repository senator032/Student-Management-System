# dictionary for storing student data
students = {}

# add student
def add_student():
    name = input('Student\'s name: ').title()
    marks = float(input('Marks: '))
    id = int(input('ID: '))

    std = {
        'name': name,
        'marks': marks,
    }
    students[id] = std
    print('\nStudent added!\n')

# delete student
def delete_student():
    id = int(input('Student\'s ID: '))

    if id in students:
        del students[id]
        print('\nInformation Deleted\n')
    else:
        print('\nStudent\'s ID does not exist\n')

# search student
def search():
    id = int(input('Student\'s ID: '))

    if id in students:
        print(f'\nName: {students[id]['name']}\nMarks: {students[id]['marks']}\n')
    else:
        print('\nStudent\'s ID does not exist\n')

# searching topper
def topper():
    if not len(students):
        print('\nStudent\'s data is empty\n')
    else:
        id = 0
        marks = 0

        for i, obj in students.items():
            if obj['marks'] > marks:
                marks = obj['marks']
                id = i

        print(f'\nName: {students[id]['name']}\nMarks: {students[id]['marks']}\n')

# average marks
def avg_marks():
    marks = [obj['marks'] for id, obj in students.items()]
    avg = sum(marks) / len(marks)

    print(f'\nAverage Marks: {avg}\n')

if __name__ == '__main__':
    print('\nWelcome to the student management system!\n')

    while True:
        print('1 Add Student', '2 Delete Student', '3 Search', '4 Topper', '5 Average Marks', '6 Exit', sep='\n')

        choice = int(input('\nEnter your choice: '))

        match choice:
            case 1:
                add_student()
            case 2:
                delete_student()
            case 3:
                search()
            case 4:
                topper()
            case 5:
                avg_marks()
            case 6:
                break
            case _:
                print('\nInvalid choice, please try again.\n')
