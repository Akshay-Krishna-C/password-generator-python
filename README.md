# Password Generator

A beginner-friendly Python command-line tool that creates secure, random passwords with customizable options, strength ratings, and local history tracking.

---

## Project Overview

This project helps users generate strong passwords without relying on online tools. It runs entirely on your machine, asks a few simple questions about your preferences, and produces a random password that meets your chosen criteria.

Every generated password is automatically saved to a local text file along with the date, time, length, and strength rating—so you can review past passwords whenever you need to.

---

## Features

- **Custom password length** — Choose any length from the minimum required up to 128 characters
- **Flexible character types**
  - Uppercase letters (A–Z) — always included
  - Lowercase letters (a–z) — always included
  - Numbers (0–9) — optional
  - Special characters (`!@#$%^&*...`) — optional
- **Guaranteed character variety** — At least one character from each enabled type is always included
- **Input validation** — Handles invalid menu choices, non-numeric input, and length out of range
- **Password strength rating** — Displays **Weak**, **Medium**, or **Strong** based on length and character diversity
- **Password history** — Saves each generated password to `password_history.txt` with timestamp
- **Interactive menu** — Generate passwords, view history, or exit at any time
- **Beginner-friendly code** — Organized into functions with clear comments

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3** | Core programming language |
| **`random`** | Cryptographically suitable random character selection |
| **`string`** | Built-in character sets (uppercase, lowercase, digits) |
| **`datetime`** | Timestamps for password history entries |
| **File I/O** | Read and write password history to a local text file |

No external packages or dependencies are required.

---

## Installation

### Prerequisites

- [Python 3.7+](https://www.python.org/downloads/) installed on your system

Verify Python is installed:

```bash
python --version
```

### Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/password-generator.git
   cd password-generator
   ```

   Or download and extract the project folder manually.

2. **No additional setup required** — the project uses only Python's standard library.

---

## Usage

Run the program from the project directory:

```bash
python main.py
```

### Menu Options

| Option | Action |
|--------|--------|
| `1` | Generate a new password |
| `2` | View saved password history |
| `3` | Exit the program |

### Generating a Password

1. Select **1** from the menu
2. Choose whether to include **numbers** (`y` / `n`)
3. Choose whether to include **special characters** (`y` / `n`)
4. Enter your desired **password length**
5. View your generated password, strength rating, and confirmation that it was saved

### Viewing History

Select **2** from the menu to display all passwords stored in `password_history.txt`.

---

## Example Output

### Generating a password

```
=== Password Generator ===

Menu:
  1. Generate a new password
  2. View password history
  3. Exit

Enter your choice (1-3): 1

Choose which character types to include:

Include numbers (0-9)? (y/n): y
Include special characters (!@#...)? (y/n): y

Enter password length (minimum 4): 16

Your generated password (16 characters):
Kp7#mQxR2v@LnWf9
Password strength: Strong

Password saved to 'password_history.txt'.
```

### Viewing password history

```
Enter your choice (1-3): 2

=== Password History ===

Date: 2026-06-10 14:32:15
Length: 16
Strength: Strong
Password: Kp7#mQxR2v@LnWf9
----------------------------------------
Date: 2026-06-10 14:28:03
Length: 10
Strength: Medium
Password: aB3kL9mN2p
----------------------------------------
```

---

## Project Structure

```
password-generator/
├── main.py                 # Main application source code
├── password_history.txt    # Auto-generated history file (created on first use)
└── README.md               # Project documentation
```

---

## Password Strength Criteria

| Rating | Criteria |
|--------|----------|
| **Strong** | Length ≥ 12, and all enabled character types are present (minimum 3 types) |
| **Medium** | Length ≥ 8, and most enabled character types are present |
| **Weak** | Does not meet Medium or Strong requirements |

---

## Future Improvements

- [ ] Add a **copy to clipboard** feature for one-click password copying
- [ ] Support **exclude similar characters** (e.g. `0`, `O`, `l`, `1`) to reduce confusion
- [ ] Add **passphrase mode** (random word combinations for easier memorization)
- [ ] Encrypt the password history file for improved local security
- [ ] Build a **graphical user interface (GUI)** using Tkinter or a web interface
- [ ] Add unit tests for password generation and strength assessment
- [ ] Allow exporting history to CSV or JSON format
- [ ] Add an option to **generate multiple passwords** at once

---

## License

This project is open source and available for educational use.

---

## Author

Built as a beginner Python project for learning functions, input validation, file handling, and secure password generation.
