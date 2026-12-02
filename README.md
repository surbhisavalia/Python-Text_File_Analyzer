# 📝 Text File Analyzer

## 📌 Project Overview

Text File Analyzer is a menu-driven Python application that reads and analyses text files.

It performs different operations such as counting lines, words and characters, finding unique words, calculating word frequency, searching for specific words, extracting email IDs and creating backup files.

It also saves the analysis results in a report file with the current date and time.

## 🎯 Objectives

- Read and display text file contents.
- Create a backup of the original text file.
- Count lines, words and characters.
- Find unique words in alphabetical order.
- Calculate the frequency of each word.
- Display the five most frequent words.
- Search for a particular word.
- Extract email IDs using regular expressions.
- Generate a timestamped report.

## 🛠️ Technologies Used

- Python
- Regular Expressions (`re`)
- Date and Time (`datetime`)
- File Handling
- Exception Handling

## 📂 Project Structure

```text
Text_File_Analyzer/
│
├── main.py
├── text_analysis.py
├── sample.txt
├── backup.txt
├── report.txt
└── README.md
```

## ⚙️ Features

### 1. Display File
Reads and displays the contents of the selected text file.

### 2. Backup File
Creates a backup copy of the original text file without overwriting it.

### 3. File Statistics
Calculates:
- Total number of lines.
- Total number of words.
- Total number of characters, including spaces and newlines.

### 4. Unique Words
Displays all unique words in alphabetical order. Uppercase and lowercase words are treated equally.

### 5. Word Frequency
Displays how many times each word occurs and lists the five most frequent words.

### 6. Search a Word
Accepts a word from the user and displays its number of occurrences.

### 7. Extract Email IDs
Uses regular expressions to identify and extract email addresses from the text file.

### 8. Save Report
Saves the analysis results into a report file with the current date and time.

## ▶️ How to Run the Project

### Step 1: Install Python
Install Python on your computer.

### Step 2: Download the Project
Download or clone this GitHub repository.

### Step 3: Open the Project in VS Code
Open the Text_File_Analyzer folder in VS Code.

### Step 4: Run the Program

Open the terminal and execute:

```bash
python main.py
```

### Step 5: Enter the Input File Name

```text
Enter file name: sample.txt
```

## 📋 Main Menu

```text
===== TEXT FILE ANALYZER =====

1. Display file
2. Backup file
3. File statistics
4. Unique words
5. Word frequency
6. Search a word
7. Extract email IDs
8. Save report
0. Exit
```

## 📊 Sample Input

```text
Python is easy. Python is powerful.
Contact: info@example.com
My email is student@gmail.com.
```

## 📈 Sample Results

- Python occurs 2 times.
- The unique words are displayed alphabetically.
- Email IDs are extracted from the file.
- Word frequency and top five words are displayed.
- File statistics are calculated automatically.

## 🧠 Python Concepts Used

- Classes and Objects
- Functions
- User-defined Modules
- Strings
- Lists
- Dictionaries
- Sets
- File Handling
- Regular Expressions
- Exception Handling
- Date and Time

## 📄 Project Report

The generated report contains:
- Date and time of analysis.
- Input file name.
- File statistics.
- Unique words.
- Word frequency.
- Top five frequent words.
- Extracted email IDs.

## 🏁 Conclusion

The Text File Analyzer project demonstrates the practical implementation of Python programming concepts.

It provides an easy way to read, process, analyse and manage text files. It also demonstrates the use of file handling, regular expressions, functions, classes and modules in a real-world application.

## 👩‍💻 Project Information

**Project Name:** Text File Analyzer

**Programming Language:** Python

**Project Type:** Mini Project

**IDE:** Visual Studio Code
