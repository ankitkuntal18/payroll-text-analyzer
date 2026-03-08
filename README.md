# Technical Assessment Repository

**Read Carefully Before You Begin!** You will be assessed on your ability to follow instructions and your engineering judgment.

---

## Coding Assessment: Real-World Engineering

Welcome! This environment is designed to mirror a modern development workflow. You have access to an AI Coding Assistant integrated into this IDE. We expect you to use it to accelerate your work, but remember **we are evaluating your engineering decisions**, not the AI’s.

### Technical Stack

**Languages:** Java or Python ONLY

**Assistant Usage:** Use the AI for boilerplate, refactoring, and debugging.

> **Note:** Please do not copy-paste this entire README file into the assistant.

### Guidelines for Success

Think of the AI as a very fast, slightly overconfident junior pair programmer. It is excellent at following directions but requires you to provide the architectural vision and the final `sanity check.`

### Ownership and Verification

You are responsible for every line of code submitted. If the AI suggests a bug or an insecure pattern and you commit it, it reflects on your assessment. Always read and understand AI-generated code before incorporating it; you may be asked to explain the logic behind specific blocks during a follow-up interview.

### Optimization

AI often provides the `most likely` solution, which may not be the most performant or secure. Ensure the final output meets the specific constraints of the problem.

### Evaluation Criteria

We are looking for how you think, rather than how fast you type:

- **Problem Decomposition**: How you break a complex task into modular, manageable parts.
- **Critical Thinking**: Your ability to spot and correct AI `hallucinations` or inefficient patterns.
- **Code Quality**: Proper naming, modularity, and robust handling of edge cases.

Good luck! We’re excited to see what you build. See below for additional instructions related to your specific assignment(s).

---

## Assignment 1: Build an employee payroll calculator with tax and deduction rules

Build a payroll calculator that computes monthly salary for employees based on their type and applicable deductions. The system must support three employee types: FULL_TIME (fixed monthly salary), PART_TIME (hourly rate × hours worked, max 120 hours/month), and CONTRACTOR (daily rate × days worked). Apply these tax brackets to gross salary: 0% for first $1000, 10% for $1001-$3000, 20% for $3001-$5000, 30% above $5000. Deductions include: health insurance ($150 flat, only for FULL_TIME), retirement contribution (5% of gross, optional flag per employee), and union dues ($50 flat if employee is union member). Implement classes: Employee (id, name, employeeType, payRate, isUnionMember, hasRetirement), PaySlip (employee, grossPay, taxAmount, deductions map, netPay), and PayrollProcessor. The PayrollProcessor must provide: calculateGrossPay(employee, hoursOrDays), calculateTax(grossPay), calculateDeductions(employee, grossPay), generatePaySlip(employee, hoursOrDays), and processMonthlyPayroll(employeeList). Round all currency values to 2 decimal places. Demonstrate with at least 6 employees covering all types and deduction combinations.

**Languages:** java, python

## Assignment 2: Analyze a text document and generate word frequency statistics

Create a text document analyzer that reads a plain text file and generates comprehensive word statistics. The analyzer must: (1) Read the input file and normalize text by converting to lowercase and removing punctuation (keep only alphanumeric characters and spaces), (2) Tokenize the text into individual words, ignoring words with fewer than 3 characters, (3) Count the frequency of each unique word and store in a map/dictionary, (4) Exclude common stop words (provide a list of at least 20: the, and, is, at, which, on, a, an, as, are, was, were, been, be, have, has, had, do, does, did), (5) Calculate statistics: total word count, unique word count, average word length, longest word, and most frequent word. Implement classes: TextReader (reads and normalizes file content), WordCounter (tokenizes and counts frequencies), and StatisticsReport (generates formatted output). Provide methods: getTopNWords(n) returning the n most frequent words sorted by count descending, getWordsStartingWith(prefix) returning matching words sorted alphabetically, and exportReport(outputFilePath) writing all statistics to a formatted text file. Include a sample text file of at least 500 words for testing.

---

### Python project structure

```
├── payroll
│   ├── __init__.py
│   ├── models.py          # Employee, PaySlip, EmployeeType
│   ├── processor.py       # PayrollProcessor logic
│   └── demo.py            # Example usage for payroll
├── text_analyzer
│   ├── __init__.py
│   ├── reader.py          # TextReader class
│   ├── counter.py         # WordCounter class
│   ├── report.py          # StatisticsReport class
│   ├── demo.py            # Example usage for text analyzer
│   └── sample.txt         # 500+ word sample input
└── README.md              # this file
```

### Running the demos

To execute the payroll calculator:

```sh
python -m payroll.demo
```

To run the text analyzer and generate a report:

```sh
python -m text_analyzer.demo
```

The text analyzer will read `text_analyzer/sample.txt` and write a report to `text_analyzer/report.txt`.

---

**Languages:** java, python
