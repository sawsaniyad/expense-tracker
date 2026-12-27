# Expense Tracker CLI

## Overview
A command-line application written in Python that
allows users to track and manage their personal expenses.

## Features

- Add expenses
- View recorded expenses
- Calculate total expenses
- Filter expenses by category
- Delete expenses
- Input validation
- Persistent JSON storage


## Data Storage
The application uses JSON for persistent data storage.

When the application starts, existing expenses are
loaded using `json.load()`.

Whenever an expense is added or deleted, the updated
expense list is saved using `json.dump()`.

The file is opened in write mode (`"w"`), which creates
the file if it does not exist and overwrites it otherwise.
Previously saved expenses are preserved in the updated list.

## Technologies
- Python 3.10+
- JSON
- Git and GitHub

## Installation and Usage
Clone the repository:

```bash
git clone https://github.com/sawsaniyad/expense-tracker.git
```

Navigate to the project directory:

```bash
cd expense-tracker
```

Run the application:

```bash
python main.py
```

No external dependencies are required.

## What I Learned
This project helped me refresh my Python programming
skills and regain my confidence in writing code
independently.

Through building this application, I practiced:

- Working with lists and dictionaries
- Exception handling and input validation
- File handling and JSON persistence
- Writing reusable functions
- Analyzing time and space complexity
- Version control using Git and GitHub