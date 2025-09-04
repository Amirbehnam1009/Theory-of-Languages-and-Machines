# Transition rules for the Turing Machine
# Format: (current_state, current_symbol): (next_state, write_symbol, direction)
positions = {
    # Initial state transitions - finding and processing the first '1'
    ('start', 'B'): ('find_a', 'B', 'r'),        # Start: move right to find first number
    ('find_a', 'B'): ('find_a', 'B', 'r'),       # Still looking for first '1'
    ('find_a', '1'): ('found_a', 'B', 'r'),      # Found first '1', mark it and move right
    ('found_a', '1'): ('found_a', '1', 'r'),     # Continue reading first number
    ('found_a', '0'): ('find_b', '0', 'r'),      # Found separator, now look for second number
    
    # Processing second number - subtraction logic
    ('find_b', '1'): ('gotostart', 'x', 'l'),    # Found '1' in second number, mark as subtracted
    ('find_b', 'x'): ('find_b', 'x', 'r'),       # Skip already marked symbols
    
    # Return to start after subtraction operation
    ('gotostart', '1'): ('gotostart', '1', 'l'), # Move left through first number
    ('gotostart', 'x'): ('gotostart', 'x', 'l'), # Move left through marked symbols
    ('gotostart', '0'): ('gotostart', '0', 'l'), # Move left through separator
    ('gotostart', 'B'): ('find_a', 'B', 'r'),    # Back to start, continue processing
    
    # Cleanup and result handling - when second number is exhausted
    ('find_b', 'B'): ('removex', '1', 'l'),      # End of tape, convert marked symbols back
    ('removex', 'x'): ('removex', '0', 'l'),     # Replace marked symbols with '0'
    ('removex', 'B'): ('halt', '0', 'l'),        # Final cleanup, halt
    ('removex', '0'): ('removex', '0', 'l'),     # Move through zeros
    
    # Handling case where first number is larger (more processing needed)
    ('find_a', '0'): ('find_x', '0', 'r'),       # Found separator, look for marked symbols
    ('find_x', 'x'): ('addx', '1', 'r'),         # Found marked symbol, add it back
    ('find_x', '0'): ('find_x', '0', 'r'),       # Skip separator
    ('find_x', '1'): ('find_x', '1', 'r'),       # Skip ones in second number
    ('addx', 'B'): ('gotostart', '1', 'l'),      # Add new '1' and return to start
    ('addx', 'x'): ('addx', 'x', 'r'),           # Skip marked symbols
    ('addx', '1'): ('addx', '1', 'r'),           # Skip ones
    
    # Final result when processing complete
    ('find_x', 'B'): ('halt', '1', 'r'),         # End of processing, halt with result

    # (Commented out section appears to be for a different comparison operation)
    # ('_a_is_larger', 'B'):('_a_is_larger_gotostart','B','l'),
    # ... additional commented transitions ...
}

# Function to simulate the Turing Machine
def calculate(str):
    head = 0  # Initialize tape head position
    status = 'start'  # Start in the initial state
    
    # Main execution loop - runs until halt state is reached
    while status != 'halt':
        # Debug output: show current tape and state/symbol
        print(str, (status, str[head]))
        
        # Get the transition rule for current state and symbol
        pos = positions[(status, str[head])]
        
        # Write the new symbol to the tape at head position
        str = str[:head] + pos[1] + str[head + 1:]
        
        # Move the head according to direction
        if pos[2] == 'r':
            head = head + 1  # Move head right
        if pos[2] == 'l':
            head = head - 1  # Move head left

        status = pos[0]  # Update to next state
    
    # Print final result after halting
    print("-->", str)

# Test cases - the Turing Machine appears to perform subtraction
str = "B110111BBBBB"  # Input: 2 (11) and 3 (111) - likely results in 2-3 operation
calculate(str)

str = "B111011BBBBB"  # Input: 3 (111) and 2 (11) - likely results in 3-2 operation  
calculate(str)