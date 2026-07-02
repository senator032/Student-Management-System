# Student Management System

A simple command-line application for managing student records with features to add, delete, search, and analyze student data.

## Features

- **Add Student**: Add a new student record with name, marks, and unique ID
- **Delete Student**: Remove a student record by their ID
- **Search Student**: Look up a specific student's information by their ID
- **Find Topper**: Identify the student with the highest marks
- **Calculate Average Marks**: Compute the average marks of all students

## Requirements

- Python 3.10+ (uses `match` statement)

## Usage

Run the program from the command line:

```bash
python main.py
```

### Menu Options

When the program starts, you'll see a menu with the following options:

```
1 - Add Student
2 - Delete Student
3 - Search
4 - Topper
5 - Average Marks
6 - Exit
```

### Example Workflow

1. **Add Student**: Select option 1, enter student name, marks, and ID
2. **Search**: Select option 3, enter student ID to view their information
3. **Find Topper**: Select option 4 to see the student with highest marks
4. **Calculate Average**: Select option 5 to view the average marks of all students
5. **Delete Student**: Select option 2 to remove a student record

## Data Structure

Student records are stored in a dictionary with the following format:

```python
{
    student_id: {
        'name': 'Student Name',
        'marks': 95.5
    }
}
```

## Notes

- Student names are automatically converted to title case
- Marks can be decimal values
- Student IDs must be unique integers
- Data is stored in memory and will be lost when the program exits (no persistent storage)
- The program validates that a student ID exists before performing search or delete operations

## Future Enhancements

- Add persistent file storage (JSON/CSV)
- Add input validation for marks range
- Display all students
- Update student information
- Export student data to file
