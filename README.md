# 📜 Automata Theory Projects

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
![Course](https://img.shields.io/badge/Course-Automata%20Theory-orange)

This repository contains my Python implementations for four core projects in Automata Theory and Formal Languages, organized into separate folders for each project.

## 📋 Project Overview

### 1. DFA String Acceptor
**📁 Folder:** `project1_dfa/`
- **Description:** A program that reads the formal specification of a Deterministic Finite Automaton (DFA) from an input file. It then interactively checks whether user-provided strings are accepted or rejected by the automaton.
- **Input Format:** The DFA is defined in a text file (`DFA_Input_1.txt`) with a specific structure:
    - Line 1: Alphabet symbols (space-separated)
    - Line 2: Set of states (space-separated)
    - Line 3: The start state
    - Line 4: The final (accepting) states (space-separated)
    - Subsequent Lines: Transition functions in the format `[current_state] [input_symbol] [next_state]`
- **Features:** Robust error handling for invalid input characters with helpful error messages.

### 2. NFA to DFA Converter (with λ-transitions)
**📁 Folder:** `project2_nfa_to_dfa/`
- **Description:** A comprehensive converter that transforms a Nondeterministic Finite Automaton (NFA) with lambda (λ) transitions into an equivalent Deterministic Finite Automaton (DFA) using the **powerset construction method**.
- **Key Algorithms:**
  - Lambda closure computation
  - State reachability analysis
  - Trap state handling for undefined transitions
- **Input:** Reads NFA definition from `NFA_Input_2.txt` (supports λ-transitions)
- **Output:** Generates equivalent DFA and writes to `DFA_Output_2.txt` in standard format

### 3. Regular Expression to NFA Converter (Thompson's Construction)
**📁 Folder:** `project3_re_to_nfa/`
- **Description:** A comprehensive compiler that transforms Regular Expressions (RE) into equivalent Non-deterministic Finite Automata (NFA) using **Thompson's Construction algorithm** with recursive parsing.
- **Input Format:** The input file `RE_Input_3.txt` has a specific structure:
    - Line 1: The alphabet symbols (space-separated)
    - Line 2: The regular expression string (supports `+` for union, `^` for Kleene star, and parentheses for grouping)
    - Example: `(a+b)^*b` describes all strings over {a, b} ending with 'b'
- **Advanced Features:**
  - Full support for concatenation, union (`+`), and Kleene star (`^`) operations
  - Parentheses handling for complex expressions
  - Exponentiation support (e.g., `a^3` for exactly 3 repetitions)
  - Epsilon (λ) transitions for proper NFA construction
- **Output:** Generates the corresponding NFA and writes its complete definition to `NFA_Output_3.txt`

### 4. Turing Machine Simulator for Piecewise Function
**📁 Folder:** `project4_turing_machine/`
- **Description:** A simulator for a Turing Machine that computes the piecewise function:
<img width="447" height="102" alt="image" src="https://github.com/user-attachments/assets/d20b4012-f7fe-4d03-a41d-8be44755d382" />

- **Implementation:** The Turing Machine takes two positive integers `x` and `y` as input (in unary representation, e.g., '3' = `'111'`) and computes the result according to the piecewise function.
- **Features:** Includes detailed tape visualization, step-by-step execution mode, and comprehensive state transition handling.

## 🚀 How to Run

1. **Prerequisites:** Ensure you have Python 3.8 or higher installed
2. **Clone the repository:**
 ```bash
 git clone <https://github.com/Amirbehnam1009/Theory-of-Languages-and-Machines>
 cd Theory-of-Languages-and-Machines
```
3. **Navigate to each project folder and run individually:**

    **Project 1: DFA Simulator**
    ``` bash
    cd 1. DFA String Acceptance
    python DFA String Acceptance.py
    ```
    The program will read `DFA_Input_1.txt` and prompt for input strings
    
    **Project 2: NFA to DFA Converter**
    
    ``` bash
    cd 2. NFA To DFA
    python NFA To DFA.py
    ```
    Reads `NFA_Input_2.txt` and generates `DFA_Output_2.txt`
    
    **Project 3: RE to NFA Converter**
    
    ``` bash
    cd 3. Regular Expression To NFA
    python Regular_Expression_To_NFA.py
    ```
    Reads `RE_Input_3.txt` and generates `NFA_Output_3.txt`
    
    **Project 4: Turing Machine Simulator**
    
    ```bash
    cd 4. Turing Machine
    python TuringMachine.py
    ```
    Prompts for input values and simulates the Turing Machine computation

## 📁 Repository Structure
``` text
Theory-of-Languages-and-Machines/
│
├── 1. DFA String Acceptance/
│   ├── DFA String Acceptance.py        # DFA string acceptor with input validation
│   ├── DFA_Input_1.txt                 # Sample DFA input
│
├── 2. NFA To DFA/
│   ├── NFA To DFA.py                   # NFA to DFA converter with λ-transition support
│   ├── NFA_Input_2.txt                 # Sample NFA input (with λ-transitions)
│   ├── DFA_Output_2.txt (generated)    # Generated DFA output from Project 2
│
├── 3. Regular Expression To NFA/
│   ├── Regular_Expression_To_NFA.py    # RE to NFA converter (Thompson's Construction)
│   ├── RE_Input_3.txt                  # Sample regular expression input
│   ├── NFA_Output_3.txt (generated)    # Generated NFA output from Project 3
│
├── 4. Turing Machine/
│   ├── TuringMachine.py                # Turing Machine simulator for piecewise function
│
└── README.md                           # This File
```
