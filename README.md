# examination-creation
# Python Activity-Based Learning

## Student Details

- **Name:** K. Tulasi
- **Roll Number:** [N26V01A0395]
- **Branch:** [CSE]
- **Section:** [5]

## Case Study 1: Examination Result and Grace-Mark Validation

### Problem Statement
Develop a Python program to process examination marks across multiple subjects, apply subject-wise passing criteria and grace-mark policies, and generate final classifications without exceeding maximum marks.

### Objectives
- Accept marks in multiple subjects.
- Validate student marks.
- Apply grace marks according to the policy.
- Calculate total marks and percentage.
- Generate final results and classifications.

### Concepts Used
- Python variables
- Lists
- For loops
- If-else statements
- Arithmetic operators
- Input and output functions

### Grace-Mark Policy
- Maximum marks per subject: 100.
- Minimum passing marks: 35.
- Maximum grace marks: 5.
- Grace marks are given only when exactly one subject is failed by 5 marks or less.

### Classification
- 75% and above: Distinction
- 60% to 74.99%: First Class
- 50% to 59.99%: Second Class
- Below 50%: Third Class

### Test Cases
1. All subjects above passing marks – Pass.
2. One subject with 33 marks – Pass after grace marks.
3. One subject with 28 marks – Fail.
4. Two failed subjects – Fail.
5. All subjects passed with 50% to 59.99% – Second Class.

### Expected Output
The program displays:
- Student name
- Subject-wise marks
- Grace marks awarded
- Total marks
- Percentage
- Final result
- Classification

### Conclusion
This program successfully processes student examination marks, validates subject-wise passing criteria, applies the specified grace-mark policy, and generates the final result and classification using basic Python programming concepts.

---

**Repository Name:** Python-Activity-Based-Learning
