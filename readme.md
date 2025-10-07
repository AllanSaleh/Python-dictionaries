# Lesson 5: Dictionaries, Sets, and Tuples - Student Exercises

## 📋 Instructions for Students

**How to use this file:**
1. Create a new Python file (e.g., `lesson5_practice.py`) for your work
2. Copy the starter code from each exercise into your Python file
3. Complete the tasks as instructed
4. Test your code and compare with expected outputs
5. Ask questions if you get stuck!

**Tip:** Work through the exercises in order - they build on each other!

---

## 🏗️ Exercise 1: Dictionary Looping Practice
**Topic:** Basic dictionary operations and looping methods  
**Time:** 5 minutes  
**Learning Goal:** Master different ways to loop through dictionaries

### Starter Code:
```python
# Copy this into your Python file
student_scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "Diana": 96}

# Task 1: Loop through and print all student names
print("=== Student Names ===")
# Your code here

# Task 2: Loop through and print all scores
print("\n=== All Scores ===")
# Your code here

# Task 3: Loop through and print "Name: Score" for each student
print("\n=== Name and Score ===")
# Your code here

# Task 4: Use .get() to safely check scores for students who might not exist
students_to_check = ["Alice", "Bob", "Charlie", "David", "Eve"]
print("\n=== Safe Score Checking ===")
# Your code here - use .get() with a default message
```

### Expected Output:
```
=== Student Names ===
Alice
Bob
Charlie
Diana

=== All Scores ===
85
92
78
96

=== Name and Score ===
Alice: 85
Bob: 92
Charlie: 78
Diana: 96

=== Safe Score Checking ===
Alice: 85
Bob: 92
Charlie: 78
David: No score recorded
Eve: No score recorded
```

---