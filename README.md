# 🏦 Python Banking Program

A simple console-based banking application written in Python. This project allows users to manage a basic bank balance through a menu-driven interface.

## 📌 Features

- **Show Balance** – Displays the current account balance.
- **Deposit** – Allows users to deposit money into their account.
- **Withdraw** – Allows users to withdraw money from their account.
- **Input Validation** – Prevents negative deposits, negative withdrawals and withdrawals exceeding the available balance.
- **Exit** – Safely terminates the program.

## 🧠 Concepts Used

This project demonstrates several fundamental Python concepts:

- Functions (`def`)
- Parameters and arguments
- Return statements
- Variables
- Conditional statements (`if`, `elif`, `else`)
- While loops
- User input (`input()`)
- Type conversion (`float()`, `int()`)
- F-strings and number formatting
- Boolean variables
- Main Guard (`if __name__ == "__main__":`)

## ⚙️ How the Program Works

### 1. `show_balance(balance)`

This function displays the user's current bank balance.

- Receives `balance` as a parameter.
- Uses an f-string to display the balance with two decimal places (`.2f`).
- Does not return a value.

### 2. `deposite()`

This function handles deposits.

- Asks the user how much money they want to deposit.
- Converts the input into a floating-point number using `float()`.
- Checks whether the amount is negative.
- If the amount is negative, it displays an error message and returns `0`.
- Otherwise, it confirms the deposit and returns the deposited amount.

### 3. `withdraw(balance)`

This function handles withdrawals.

- Receives the current balance as a parameter.
- Asks the user how much money they want to withdraw.
- Checks whether the withdrawal exceeds the available balance.
- Prevents negative withdrawal amounts.
- Returns `0` if the transaction is invalid.
- Returns the requested withdrawal amount if the transaction is valid.

### 4. `main()`

This is the main function responsible for running the banking application.

It initializes two variables:

- `balance = 0` – Starting account balance.
- `is_running = True` – Controls the main program loop.

The program uses a `while` loop to repeatedly display the banking menu until the user chooses to exit.

Menu options:

1. Show Balance
2. Deposit
3. Withdraw
4. Exit

Depending on the user's choice, the program calls the appropriate function.

**Balance updates:**

- Deposit: `balance += deposite()`
- Withdrawal: `balance -= withdraw(balance)`

### 5. Main Guard

```python
if __name__ == "__main__":
    main()
```

This ensures that the `main()` function runs only when the Python file is executed directly, rather than when it is imported as a module.

## ▶️ How to Run

1. Make sure Python is installed.
2. Clone or download this repository.
3. Open the project in PyCharm or another Python IDE.
4. Run the Python file.

```bash
python banking.py
```

## 🎯 Project Goal

The goal of this project was to practice Python fundamentals by building a simple banking application with functions, conditional logic, loops and basic transaction validation.

This is a beginner-level project and a step towards building more complex Python applications.

## 🛠️ Technologies

- Python 3
