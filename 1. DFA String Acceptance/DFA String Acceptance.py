import sys

# Read the DFA definition from file
f = open("DFA_input_1.txt", "r")
lines = f.readlines()

# Parse the alphabet (first line)
Alphabet = lines[0].rstrip().split()

# Parse the states of the DFA (second line)
States_Of_Dfa = lines[1].rstrip().split()

# Parse the starting state (third line)
Starting_State_Of_Dfa = lines[2].rstrip()

# Parse the final/accepting states (fourth line)
Final_State_Of_Dfa = lines[3].rstrip().split()

# Parse the transition function (remaining lines)
Dfa_Delta = []
for line in lines[4:]:
    transition = line.rstrip().split()
    Dfa_Delta.append(transition)

f.close()

# Get input string from user
input_string = input()

# Initialize current state to the starting state
State = Starting_State_Of_Dfa

# Process each character in the input string
for letter in input_string:
    # Check if the character is in the defined alphabet
    if letter in Alphabet:
        # Find the appropriate transition for current state and input character
        for transition in Dfa_Delta:
            # Check if transition matches current state and input character
            if transition[0] == State and transition[1] == letter:
                # Update current state according to transition function
                State = transition[2]
                break
    else:
        # Handle invalid input character
        print(f"The Input Format Is Invalid, Possible Letters To Use: {','.join(list(Alphabet))}")
        sys.exit()

# Check if final state is an accepting state
if State in Final_State_Of_Dfa:
    print("Accepted")
else:
    print("Denied")