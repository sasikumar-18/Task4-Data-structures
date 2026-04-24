# Task 4 - Data Structures

## Internship

**Edutech Solution - Python Development Internship** 

---

## Objective

The objective of this task is to understand how different Python data structures work and how they can be used together to solve real-world problems.
In this task, we focused on **Lists, Tuples, Dictionaries, and Sets**, and used them to clean and process a dataset efficiently.

---

## Tools Used

* Python Programming Language
* VS Code / PyCharm (or any Python IDE)

---

## Dataset Explanation

We used a sample dataset of students. Each student record is stored as a **dictionary**, and all student records are stored inside a **list**.

### Example:

```python
{"name": "Sasi", "marks": [80, 90, 85]}
```

### Structure:

* The outer structure is a **List** → stores multiple students
* Each student is a **Dictionary** → stores key-value pairs
* The marks are stored as a **List inside a Dictionary** → this is called a **nested data structure**

---

## Concepts Used (With Explanation)

### 🔹 List

A list is a collection of items that can be changed (mutable).
We used lists to store multiple student records and marks.

---

### 🔹 Tuple

A tuple is similar to a list but cannot be changed (immutable).
We used tuples to:

* Convert marks into a fixed format
* Help remove duplicate records using sets

---

### 🔹 Dictionary

A dictionary stores data in **key-value pairs**.
We used dictionaries to represent each student and also to create a mapping like:

```python
Name → Average Marks
```

---

### 🔹 Set

A set stores only **unique values**.
We used a set to remove duplicate student records by converting data into a hashable format.

---

## What I Implemented (Step-by-Step Explanation)

### 1. Removing Duplicates

Some student records were repeated.
To fix this:

* Converted marks list → tuple (because tuple is hashable)
* Used a set to track already seen records
* Stored only unique students

---

### 2. Calculating Average Marks

For each student:

* Added all marks using `sum()`
* Divided by number of subjects using `len()`
* Stored result as a new key: `"average"`

---

### 3. Creating Dictionary (Name → Average)

Used **dictionary comprehension** to create a new dictionary where:

* Key = Student name
* Value = Average marks

---

### 4. Filtering Top Students

Used **list comprehension** to select only students whose:

* Average marks are greater than 80

---

### 5. Using Tuple for Final Output

Converted student names into a **tuple** to make the data:

* Fixed (immutable)
* Safe from accidental changes

---

## Output Explanation

The program generates:

*  Cleaned dataset (duplicates removed)
*  Dictionary of student averages
*  List of top-performing students
*  Tuple of student names

---
## List vs Tuple (Clear Difference)
      List vs Tuple
Feature |	List	    | Tuple
Mutable |    Yes        | No
Syntax  |     [ ]	    | ( )
Use Case|  Dynamic data	| Fixed data
---


## When to Use Dictionary?

Use a dictionary when:

* You need to store **data with labels (keys)**
* You want **fast access to values**
* You are working with structured data (like APIs or JSON)

---

## Conclusion

This task helped me understand how different Python data structures can be combined to solve real-world problems like data cleaning and analysis.
I also learned how to write efficient and readable code using comprehensions and proper data handling techniques.

---

## Author

**Sasikumar**
