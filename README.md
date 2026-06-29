# 🧮 CLI Calculator

A simple yet robust Command Line Interface (CLI) Calculator built with Python. This application performs basic arithmetic operations through an interactive menu-driven interface while demonstrating clean coding practices, modular programming, and input validation.

---

## 📌 Features

- ➕ Addition
- ➖ Subtraction
- ✖️ Multiplication
- ➗ Division
- 🔄 Menu-driven interface
- ✅ Input validation for numeric values
- 🚫 Division-by-zero handling
- 🔁 Continuous execution until the user chooses to exit
- 🧩 Modular design using separate functions for each operation

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **IDE:** Visual Studio Code (or any Python-compatible editor)

---

## 📂 Project Structure

```
CLI-Calculator/
│
├── calculator.py
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/amritaruhela/Calculator - Elevate Labs - Task.git
```

### 2. Navigate to the Project Directory

```bash
cd CLI-Calculator
```

### 3. Run the Application

```bash
python calculator.py
```

---

## 📖 Usage

After launching the application, you'll see a menu similar to:

```
===============================
      SIMPLE CLI CALCULATOR
===============================
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Exit
===============================
```

Select the desired operation, enter two numbers, and the calculator will display the result.

---

## 💻 Example

```
Choose an option (1-5): 3

Enter first number: 12
Enter second number: 8

Result:
12.0 * 8.0 = 96.0
```

---

## ⚠️ Error Handling

The application gracefully handles common errors such as:

- Invalid (non-numeric) input
- Division by zero
- Invalid menu selection

Example:

```
Enter first number: hello

Invalid input! Please enter numeric values.
```

---

## 🎯 Learning Objectives

This project demonstrates:

- Python functions
- Conditional statements
- Loops
- Exception handling (`try-except`)
- User input handling
- Modular programming
- Clean code organization

---

## 📈 Future Enhancements

- Scientific calculator functions
- Power and square root operations
- Calculation history
- Command-line arguments support
- Graphical User Interface (Tkinter)
- Unit tests using `unittest` or `pytest`

---

## 👨‍💻 Author

**Amrita Ruhela**

B.Tech Computer Science Engineering (Data Science & Machine Learning)

---

## 📜 License

This project is developed for educational and internship assessment purposes.