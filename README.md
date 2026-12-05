# ELEC 4 - Python Programming

**Name:** GALLANONGO, GILBERT B.

**Section:** IV-BSIT B

## Set 1

| Activity | Description | Folder |
| --- | --- | --- |
| P1: Student Grade Calculator | Enter grades and display the average, highest, lowest, and pass/fail result. | [P1](set1/p1/) |
| P2: Custom Module | Use student_utils and datetime to generate a grade report. | [P2](set1/p2/) |
| P3: Student Record Manager | Add, remove, search, and display students with duplicate prevention. | [P3](set1/p3/) |
| P4: Safe Menu Program | Divide numbers and read text files with exception handling. | [P4](set1/p4/) |

## How to run

Install Python 3 and check it with:

```sh
python --version
```

These activities use the Python standard library. No additional packages or virtual environment are required. Run the following commands from the repository root. Follow the prompts in the terminal; each menu program has an Exit option.

### P1: Student Grade Calculator

```sh
python set1/p1/p1_grade_calculator.py
```

Choose Enter Grades, enter values from 0 to 100, then choose View Results. A passing average is 75.

![Screenshot](set1/p1/screenshots/01-grade-results.png)

### P2: Custom Module

```sh
python set1/p2/p2_main.py
```

Enter the number of grades and each grade. Keep student_utils.py in the same folder as p2_main.py so the imports work.

![Screenshot](set1/p2/screenshots/01-module-report.png)

### P3: Student Record Manager

```sh
python set1/p3/p3_record_manager.py
```

Use the menu to add, remove, search, or display students. Names are checked without case sensitivity to prevent duplicates. Search accepts part of a name; records are stored in memory for the current run.

![Screenshot](set1/p3/screenshots/01-add-and-duplicate.png)

![Screenshot](set1/p3/screenshots/02-search-display-remove.png)

### P4: Safe Menu Program

```sh
python set1/p4/p4_exceptions.py
```

Choose 1 to divide two numbers, 2 to open a text file, or 3 to exit. When running from the repository root, enter `set1/p4/sample.txt` as the file name to open the included sample.

To run from the activity folder instead:

```sh
cd set1/p4
python p4_exceptions.py
```

Then enter `sample.txt` when asked for a file name. File names are resolved relative to the terminal's current folder. Return to the repository root with `cd ../..`.

![Screenshot](set1/p4/screenshots/05-successful-operations.png)

![Screenshot](set1/p4/screenshots/01-invalid-number.png)

## Files

Each activity contains its source files and a screenshots folder. The sample text file for P4 is in set1/p4/. Python caches, virtual environments, .env, and OS junk files are excluded by .gitignore.

## Set 2 Activities

Submission branch: `set-2`

| Activity | Folder | Description |
| --- | --- | --- |
| P5 | [File System](set2/p5/) | Persistent student records |
| P6 | [Recursion](set2/p6/) | Four recursive functions |
| P7 | [Classes](set2/p7/) | Student, Subject, and Section objects |
| P8 | [Inheritance](set2/p8/) | Inheritance and polymorphism |

### Run P5

```sh
python set2/p5/p5_file_system.py
```

![P5](set2/p5/screenshots/01-saved-inputted_records.png)

### Run P6

```sh
python set2/p6/p6_recursion.py
```

![P6](set2/p6/screenshots/02-fibonacci.png)

### Run P7

```sh
python set2/p7/p7_classes.py
```

![P7](set2/p7/screenshots/03-section.png)

### Run P8

```sh
python set2/p8/p8_inheritance.py
```

![P8](set2/p8/screenshots/01-polymorphism.png)
