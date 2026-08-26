# 📜 Automata Theory Projects

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
![Course](https://img.shields.io/badge/Course-Automata%20Theory-orange)

This repository contains robust Python implementations of four core projects in Automata Theory and Formal Languages. Designed with clean architecture, type hinting, and comprehensive error handling, this project demonstrates the practical application of theoretical computer science concepts.

---

## 📋 Project Overview

### 1. DFA String Acceptor
**📁 Folder:** `1_dfa_string_acceptance/`
- **Description:** A program that reads the formal specification of a Deterministic Finite Automaton (DFA) from an input file and interactively checks whether user-provided strings are accepted or rejected.
- **Input Format:** The DFA is defined in `dfa_input_1.txt`:
  - Line 1: Alphabet symbols (space-separated)
  - Line 2: Set of states (space-separated)
  - Line 3: The start state
  - Line 4: The final (accepting) states (space-separated)
  - Subsequent Lines: Transition functions as `[current_state] [input_symbol] [next_state]`
- **Features:** Robust error handling for invalid input characters and malformed configuration files.

### 2. NFA to DFA Converter (with λ-transitions)
**📁 Folder:** `2_nfa_to_dfa/`
- **Description:** A comprehensive converter that transforms a Nondeterministic Finite Automaton (NFA) with lambda (λ) transitions into an equivalent DFA using the **powerset construction method**.
- **Key Algorithms:** 
  - Lambda (ε) closure computation
  - State reachability analysis
  - Trap state handling for undefined transitions
- **Input/Output:** Reads from `nfa_input_2.txt` and generates an equivalent DFA in `dfa_output_2.txt`.

### 3. Regular Expression to NFA Converter (Thompson's Construction)
**📁 Folder:** `3_re_to_nfa/`
- **Description:** A compiler that transforms Regular Expressions (RE) into equivalent NFAs using **Thompson's Construction algorithm** with recursive parsing.
- **Input Format:** Defined in `re_input_3.txt`:
  - Line 1: Alphabet symbols (space-separated)
  - Line 2: The regular expression string (supports `+` for union, `^` for Kleene star, and parentheses for grouping). *Example: `(a+b)^*b`*
- **Advanced Features:** 
  - Full support for concatenation, union (`+`), and Kleene star (`^`)
  - Parentheses handling for complex nested expressions
  - Exponentiation support (e.g., `a^3` for exactly 3 repetitions)
  - Proper epsilon (λ) transition generation

### 4. Turing Machine Simulator for Piecewise Function
**📁 Folder:** `4_turing_machine/`
- **Description:** A simulator for a Turing Machine that computes a specific piecewise mathematical function:
  <img width="447" height="102" alt="Piecewise Function" src="https://github.com/user-attachments/assets/d20b4012-f7fe-4d03-a41d-8be44755d382" />
- **Implementation:** Takes two positive integers `x` and `y` as input (in unary representation, e.g., `3` = `'111'`) and computes the result.
- **Features:** Detailed tape visualization, step-by-step execution mode, and comprehensive state transition logging.

---

## 🚀 How to Run

### 1. Prerequisites: 
Ensure you have **Python 3.8 or higher** installed. No external dependencies are required, as this project utilizes the Python Standard Library.
### 2. **Clone the repository:**
 ```bash
 git clone <https://github.com/Amirbehnam1009/Theory-of-Languages-and-Machines>
 cd Theory-of-Languages-and-Machines
```
### 3. Execute Projects
Navigate to each project folder and run the respective Python script:

**Project 1: DFA Simulator**
```bash
cd 1_dfa_string_acceptance
python dfa_acceptor.py
```
(The program will read `DFA_Input_1.txt` and prompt for input strings)
    
**Project 2: NFA to DFA Converter**
    
``` bash
cd 2. NFA To DFA
python NFA To DFA.py
```
(Reads `Nfa_Input_2.txt` and generates `Dfa_Output_2.txt`.)
    
**Project 3: RE to NFA Converter**
``` bash
cd 3. Regular Expression To NFA
python Regular_Expression_To_NFA.py
```
(Reads `RE_Input_3.txt` and generates `NFA_Output_3.txt)

**Project 4: Turing Machine Simulator**
```bash
cd 4. Turing Machine
python TuringMachine.py
```
(Prompts for unary input values and simulates the computation step-by-step.)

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
