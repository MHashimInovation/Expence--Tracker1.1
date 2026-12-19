# 💰 Smart Expense Tracker

### A Python-Based Personal Expense Management System

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Application](https://img.shields.io/badge/Application-CLI-black)
![Storage](https://img.shields.io/badge/Storage-JSON-orange)
![Project](https://img.shields.io/badge/Project-First%20Python%20Project-green)

**Smart Expense Tracker** is a terminal-based personal expense management application developed using Python. It was my first practical project after learning Python fundamentals, where I applied programming concepts to build an application that organizes daily expenses, handles user accounts, and stores financial records.

The project focuses on applying Python fundamentals to a real-world problem through object-oriented programming, file handling, data serialization, user authentication, exception handling, and modular code organization.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Project Objectives](#-project-objectives)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Application Architecture](#-application-architecture)
- [How It Works](#-how-it-works)
- [Expense Management System](#-expense-management-system)
- [User Authentication and Security](#-user-authentication-and-security)
- [Python Concepts Implemented](#-python-concepts-implemented)
- [Installation and Setup](#-installation-and-setup)
- [Running the Application](#-running-the-application)
- [Data Storage](#-data-storage)
- [Current Limitations](#-current-limitations)
- [Future Improvements](#-future-improvements)
- [Learning Outcomes](#-learning-outcomes)
- [Author](#-author)

---

## 📖 Project Overview

Managing personal expenses is an important part of financial planning. This project was developed to provide a simple terminal-based solution for recording and organizing daily spending.

The application is designed around individual user accounts. Its expense-entry module collects spending information across predefined categories, calculates the total amount, and saves the resulting data in JSON format.

The project also explores account registration, authentication, password hashing, encrypted account information, and user-specific data directories.

**Project Type:** Command-Line Application (CLI)  
**Programming Language:** Python  
**Development Level:** Beginner / Foundational Intermediate  
**Primary Purpose:** Practical implementation of Python programming fundamentals.

## 🎯 Project Objectives

- Apply Python fundamentals to a practical application.
- Understand how multiple Python modules interact.
- Implement object-oriented programming.
- Develop a basic user registration and authentication system.
- Understand file handling and persistent data storage.
- Work with JSON serialization and deserialization.
- Practice exception handling and input validation.
- Organize user information and expense records.

## ✨ Features

### 1. Terminal-Based Interface
- Interactive command-line menu.
- Text-based application navigation.
- Formatted application banners.
- User input through the terminal.

### 2. User Registration
- Collects user information, including name, age, email, and password.
- Performs basic input validation.
- Uses the Fernet encryption library to encrypt registration information.
- Generates individual encryption keys.

### 3. User Authentication
- Email-based login.
- Password input using Python's `getpass` module.
- Password hashing using PBKDF2-HMAC with SHA-256.
- Random salt generation.
- Secure hash comparison using `hmac.compare_digest()`.

### 4. Expense Recording
Users can record expenses under the following categories:

| Category | Description |
|---|---|
| Breakfast | Morning food expenses |
| Lunch | Afternoon meal expenses |
| Dinner | Evening meal expenses |
| Investment | Investment-related amounts |
| Shopping / Outing | Shopping and recreational expenses |

Each category accepts:
- Expense amount.
- Expense description.

### 5. Automatic Expense Calculation
The application iterates through the expense data, identifies integer values, and calculates the combined expense amount.

The calculated total is stored alongside the expense records.

### 6. JSON-Based Storage
- Stores expense information in JSON files.
- Organizes expense records by user.
- Uses separate files for individual expense entries.
- Uses Python's JSON module for serialization.

---

## 🛠 Technology Stack

| Technology / Module | Purpose |
|---|---|
| Python | Core programming language |
| JSON | Data serialization and storage |
| OS | File and directory management |
| PyFiglet | ASCII-style terminal banners |
| Termcolor | Colored terminal output |
| Getpass | Hidden password input |
| Hashlib | Password hashing |
| HMAC | Secure hash comparison |
| Secrets | Cryptographically secure random salt generation |
| Cryptography (Fernet) | Encryption of registration information |
| Pathlib | Filesystem path handling |

### Python Standard Library

The project uses several built-in Python modules:

- `json`
- `os`
- `hashlib`
- `hmac`
- `secrets`
- `getpass`
- `pathlib`

### External Libraries

- `pyfiglet`
- `termcolor`
- `cryptography`

---

## 📂 Project Structure

The repository contains the following main files and directories:

```text
Expence--Tracker1.1/
│
├── main.py
│
├── Rigester.py
│
├── Login.py
│
├── Add_Expnence.py
│
├── OTM.txt
│
├── Cridantional/
│
├── Key_Data/
│
├── Database/
│
├── SSLM/
│
├── __pycache__/
│
└── README.md
```

### File Responsibilities

| File / Directory | Responsibility |
|---|---|
| `main.py` | Application entry point and main navigation menu. |
| `Rigester.py` | Collects user registration information and handles encrypted registration storage. |
| `Login.py` | Implements account loading, password hashing, and login authentication. |
| `Add_Expnence.py` | Collects expense information, calculates totals, and saves expense records. |
| `OTM.txt` | Stores the current user's email for use by the expense module. |
| `Cridantional/` | Stores encrypted registration information. |
| `Key_Data/` | Stores Fernet encryption keys. |
| `Database/` | Intended location for user-specific expense records. |
| `SSLM/` | Contains a bundled Python package directory. |
| `__pycache__/` | Python-generated bytecode cache. |

*Note: Some directories and runtime files are generated or populated during application execution. The exact runtime structure depends on the registration and login operations.*

---

## ⚙️ Application Architecture

The application uses a modular programming approach, separating different responsibilities into individual Python files.

### 1. Main Module — `main.py`

Responsible for:
- Displaying the application interface.
- Presenting registration and login options.
- Importing other Python modules.
- Navigating between application menus.
- Handling basic input errors.

### 2. Registration Module — `Rigester.py`

Implements a registration class called `Register`.

Important methods:

- `__init__()` — Initializes user information.
- `Store()` — Encrypts and stores registration information.
- `Making_Directory()` — Creates user-specific directories.
- `Run()` — Collects and validates registration information.

### 3. Authentication Module — `Login.py`

Handles:
- Loading user records.
- Generating password hashes.
- Creating user accounts through `create_user()`.
- Validating login credentials through `INPUT()`.
- Maintaining the current user's session identifier.

Important technical implementation:

```python
hashlib.pbkdf2_hmac(
    "sha256",
    password.encode("utf-8"),
    bytes.fromhex(salt),
    300_000
)
```

### 4. Expense Module — `Add_Expnence.py`

Implements the `Adding_Expense` class.

Important methods:

- `__init__()` — Initializes the expense-management object.
- `Store_Data()` — Collects expense information, calculates the total, and writes the JSON record.
- `initpoint()` — Initializes the expense-entry interface.

---

## 🔄 How It Works

The intended application workflow consists of the following stages:

**Stage 1 — Application Initialization**

The application starts from `main.py` and displays the main terminal menu.

**Stage 2 — User Registration**

The registration module collects the user's personal information and processes the registration data.

**Stage 3 — Authentication**

The login module checks the submitted email and password against its stored account records.

**Stage 4 — Expense Entry**

After successful authentication, the expense module collects the user's daily spending information.

**Stage 5 — Expense Calculation**

The application iterates over the expense dictionary and calculates the total of the numerical expense values.

**Stage 6 — Data Persistence**

The collected information is serialized into JSON format and saved to the user's designated directory.

---

## 💵 Expense Management System

The expense module uses a Python dictionary to organize expense information.

### Example Data Structure

```python
Data = {
    "BreakFast": [200, "Tea and breakfast"],
    "Lunch": [300, "Lunch expenses"],
    "Dinner": [250, "Dinner expenses"],
    "Investment": [500, "Investment amount"],
    "Sopping/Outing": [150, "Shopping expenses"],
    "Total": 0
}
```

### Expense Calculation Logic

The application uses nested loops and type checking to calculate the total.

```python
total = 0

for Inner in Data.values():

    if isinstance(Inner, list):

        for last in Inner:

            if isinstance(last, int):

                total += last

Data.update({"Total": total})
```

### Expected Output

```text
Breakfast:    200
Lunch:        300
Dinner:       250
Investment:   500
Shopping:     150
-------------------
Total:       1400
```

This approach demonstrates dictionary iteration, nested loops, conditional statements, and runtime type checking.

---

## 🔐 User Authentication and Security

The project explores two different approaches to protecting user information.

### Password Hashing

The login module uses:

- PBKDF2-HMAC.
- SHA-256.
- Randomly generated salts.
- 300,000 hashing iterations.
- Constant-time hash comparison.

### Registration Encryption

The registration module uses Fernet symmetric encryption to encrypt collected account information.

The encryption keys are generated using Fernet and stored separately from the encrypted registration files.

**Security note:** The current implementation is an educational project, not a production-ready authentication system. The encryption keys and encrypted records are stored within the same project environment, and the registration and login implementations are not yet integrated correctly.

---

## 🧠 Python Concepts Implemented

This project demonstrates practical applications of several Python programming concepts.

| Concept | Application |
|---|---|
| Variables | Storing user and expense information |
| Data Types | Strings, integers, dictionaries and lists |
| Conditional Statements | Menu navigation and validation |
| Loops | Repeated input and expense calculations |
| Functions | Modular application operations |
| Classes and Objects | Registration and expense-management classes |
| Constructors | Initializing object attributes |
| Encapsulation | Private registration attributes |
| Exception Handling | Managing input and file-related errors |
| File Handling | Reading and writing application data |
| JSON | Structured data storage |
| Modules and Imports | Separating application responsibilities |
| List and Dictionary Operations | Organizing expense records |
| Type Checking | Identifying numerical expense values |
| Path Management | Creating and accessing directories |
| Password Hashing | Protecting authentication credentials |
| Encryption | Protecting registration information |

---

## 💻 Installation and Setup

### Prerequisites

- Python 3.10 or later recommended.
- Git.
- A terminal or command-line environment.

### 1. Clone the Repository

```bash
git clone https://github.com/MHashimInovation/Expence--Tracker1.1.git
```

### 2. Navigate to the Project Directory

```bash
cd Expence--Tracker1.1
```

### 3. Install Dependencies

```bash
pip install pyfiglet termcolor cryptography
```

### 4. Run the Application

```bash
python main.py
```

**Important:** The published version currently has integration and missing-module issues. Installation alone does not guarantee that all application workflows will execute successfully. See [Current Limitations](#-current-limitations).

---

## 🗃 Data Storage

The application uses file-based storage rather than a relational database.

### JSON Storage

Expense records are stored using Python's `json` module.

Example:

```json
{
    "BreakFast": [
        200,
        "Tea and breakfast"
    ],
    "Lunch": [
        300,
        "Lunch expenses"
    ],
    "Dinner": [
        250,
        "Dinner expenses"
    ],
    "Investment": [
        500,
        "Investment amount"
    ],
    "Sopping/Outing": [
        150,
        "Shopping expenses"
    ],
    "Total": 1400
}
```

### File Management

The application uses the `os` module for:
- Creating directories.
- Checking file existence.
- Constructing file paths.
- Saving user-specific records.

---

## ⚠️ Current Limitations

The repository represents an early development version. The following areas require further work:

1. Registration and login currently use different account-storage mechanisms and need integration.
2. The `Viwe_Data` module referenced in `main.py` is not included in the displayed repository file listing.
3. The Update Data menu option does not have an implemented operation in the supplied main module.
4. Input validation and error handling need further improvement.
5. Dependency management should be formalized using `requirements.txt`.
6. Sensitive runtime files and encryption keys should not be committed to a public repository.
7. The application should use a more consistent and secure session-management approach.

These limitations are documented to distinguish implemented functionality from planned functionality.

---

## 🚀 Future Improvements

Potential improvements for future versions include:

- Complete integration of registration and authentication.
- Implement expense viewing and updating.
- Add expense deletion functionality.
- Introduce date-based expense reports.
- Add monthly and yearly expense summaries.
- Implement graphical expense visualization.
- Introduce CSV and Excel export functionality.
- Replace file-based account management with SQLite.
- Improve input validation and error handling.
- Implement automated testing.
- Develop a graphical user interface.
- Introduce a more maintainable application architecture.

---

## 📚 Learning Outcomes

Building this project provided practical experience in:

- Translating a real-world problem into a Python application.
- Structuring code across multiple modules.
- Applying object-oriented programming.
- Managing persistent application data.
- Working with JSON files.
- Implementing basic authentication mechanisms.
- Understanding encryption and password hashing.
- Debugging logical and file-handling errors.
- Developing a complete application workflow.

This project represents an important milestone in my Python development journey: moving from learning individual programming concepts to combining them into a practical application.

---

## 👨‍💻 Author

**Muhammad Hashim**

Python Developer | AI & Generative AI Learner | Technology Enthusiast

- GitHub: [@MHashimInovation](https://github.com/MHashimInovation)
- Project Repository: [Smart Expense Tracker](https://github.com/MHashimInovation/Expence--Tracker1.1)

---

⭐ If you find this project interesting, consider giving the repository a star.

*Built as my first practical Python project, with a focus on learning, experimentation, and continuous improvement.*
