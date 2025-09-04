import re

class NFABuilder:
    """
    A class to convert regular expressions to Non-deterministic Finite Automata (NFA)
    using recursive parsing and Thompson's construction principles.
    """
    
    def __init__(self):
        self.alphabet = []          # Input alphabet symbols
        self.state_counter = 0      # Counter for generating unique state names
        self.automata_counter = 0   # Counter for tracking automata instances
        
    def read_input_file(self, filename):
        """
        Read and parse the input file containing alphabet and regular expression.
        
        Args:
            filename (str): Path to the input file
            
        Returns:
            tuple: (alphabet_list, regex_expression)
        """
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                lines = file.readlines()
            
            # Extract alphabet from first line (space-separated)
            alphabet_chars = lines[0].strip().split()
            # Extract regular expression from second line
            regex_pattern = lines[1].strip()
            
            return alphabet_chars, regex_pattern
            
        except FileNotFoundError:
            print(f"Error: Input file '{filename}' not found.")
            return [], ""
        except Exception as e:
            print(f"Error reading input file: {e}")
            return [], ""
    
    def create_new_automaton(self, states, start_states, accept_states, transitions):
        """
        Create a new automaton object with properly formatted state names.
        
        Args:
            states: List of state identifiers
            start_states: List of initial states
            accept_states: List of accepting states
            transitions: List of transition rules
            
        Returns:
            dict: Automaton representation
        """
        automaton_id = f"A{self.automata_counter}"
        self.automata_counter += 1
        
        # Create unique state names by prefixing with automaton ID
        state_mapping = {}
        formatted_states = []
        
        for i, state in enumerate(states):
            new_name = f"{automaton_id}S{i}"
            state_mapping[state] = new_name
            formatted_states.append(new_name)
        
        # Format transitions with new state names
        formatted_transitions = []
        for src, symbol, dest in transitions:
            formatted_transitions.append([
                state_mapping[src], symbol, state_mapping[dest]
            ])
        
        return {
            'states': formatted_states,
            'start_states': [state_mapping[s] for s in start_states],
            'accept_states': [state_mapping[s] for s in accept_states],
            'transitions': formatted_transitions
        }
    
    def build_character_automaton(self, character):
        """
        Construct a basic automaton that recognizes a single character.
        
        Args:
            character (str): The input character to recognize
            
        Returns:
            dict: Automaton for the single character
        """
        # Create two states: start and accept
        state1 = f"temp_{self.state_counter}"
        state2 = f"temp_{self.state_counter + 1}"
        self.state_counter += 2
        
        # Single transition: state1 --character--> state2
        transition = [(state1, character, state2)]
        
        return self.create_new_automaton(
            states=[state1, state2],
            start_states=[state1],
            accept_states=[state2],
            transitions=transition
        )
    
    def concatenate_automata(self, automaton1, automaton2):
        """
        Combine two automata through concatenation (sequential composition).
        
        Args:
            automaton1: First automaton
            automaton2: Second automaton
            
        Returns:
            dict: Concatenated automaton
        """
        # Merge states from both automata
        combined_states = automaton1['states'] + automaton2['states']
        
        # Start with first automaton's start states
        combined_start = automaton1['start_states']
        
        # Accept with second automaton's accept states
        combined_accept = automaton2['accept_states']
        
        # Combine all transitions
        combined_transitions = automaton1['transitions'] + automaton2['transitions']
        
        # Add epsilon transition from first automaton's accept to second's start
        for accept_state in automaton1['accept_states']:
            for start_state in automaton2['start_states']:
                combined_transitions.append([accept_state, 'λ', start_state])
        
        return self.create_new_automaton(
            states=combined_states,
            start_states=combined_start,
            accept_states=combined_accept,
            transitions=combined_transitions
        )
    
    def union_automata(self, automaton1, automaton2):
        """
        Create union of two automata (alternation).
        
        Args:
            automaton1: First automaton
            automaton2: Second automaton
            
        Returns:
            dict: Union automaton
        """
        # Create new start and accept states
        new_start = f"union_start_{self.state_counter}"
        new_accept = f"union_accept_{self.state_counter + 1}"
        self.state_counter += 2
        
        # Combine all states plus new ones
        combined_states = [new_start, new_accept] + automaton1['states'] + automaton2['states']
        
        # New automaton starts at the new start state
        combined_start = [new_start]
        
        # New automaton accepts at the new accept state
        combined_accept = [new_accept]
        
        # Combine all transitions
        combined_transitions = automaton1['transitions'] + automaton2['transitions']
        
        # Add epsilon transitions from new start to both automata's starts
        for start_state in automaton1['start_states']:
            combined_transitions.append([new_start, 'λ', start_state])
        for start_state in automaton2['start_states']:
            combined_transitions.append([new_start, 'λ', start_state])
        
        # Add epsilon transitions from both automata's accepts to new accept
        for accept_state in automaton1['accept_states']:
            combined_transitions.append([accept_state, 'λ', new_accept])
        for accept_state in automaton2['accept_states']:
            combined_transitions.append([accept_state, 'λ', new_accept])
        
        return self.create_new_automaton(
            states=combined_states,
            start_states=combined_start,
            accept_states=combined_accept,
            transitions=combined_transitions
        )
    
    def apply_kleene_star(self, automaton):
        """
        Apply Kleene star operation (zero or more repetitions).
        
        Args:
            automaton: Input automaton
            
        Returns:
            dict: Star automaton
        """
        # Create new start and accept states
        new_start = f"star_start_{self.state_counter}"
        new_accept = f"star_accept_{self.state_counter + 1}"
        self.state_counter += 2
        
        # Combine existing states with new ones
        combined_states = [new_start, new_accept] + automaton['states']
        combined_start = [new_start]
        combined_accept = [new_accept]
        
        # Start with original transitions
        combined_transitions = automaton['transitions'].copy()
        
        # Epsilon from new start to original start
        for start_state in automaton['start_states']:
            combined_transitions.append([new_start, 'λ', start_state])
        
        # Epsilon from new start to new accept (zero repetitions)
        combined_transitions.append([new_start, 'λ', new_accept])
        
        # Epsilon from original accept to original start (loop back)
        for accept_state in automaton['accept_states']:
            combined_transitions.append([accept_state, 'λ', new_accept])
            for start_state in automaton['start_states']:
                combined_transitions.append([accept_state, 'λ', start_state])
        
        return self.create_new_automaton(
            states=combined_states,
            start_states=combined_start,
            accept_states=combined_accept,
            transitions=combined_transitions
        )
    
    def apply_exponent(self, automaton, power):
        """
        Apply exponent operation (exact number of repetitions).
        
        Args:
            automaton: Input automaton
            power: Number of repetitions (int or '*' for Kleene star)
            
        Returns:
            dict: Exponent automaton
        """
        if power == '*':
            return self.apply_kleene_star(automaton)
        
        try:
            repetitions = int(power)
            if repetitions == 0:
                # Zero repetitions = empty string automaton
                return self.build_character_automaton('λ')
            
            # For positive integer exponents, concatenate n times
            result = automaton
            for _ in range(repetitions - 1):
                result = self.concatenate_automata(result, automaton)
            return result
            
        except ValueError:
            print(f"Warning: Invalid exponent '{power}', treating as Kleene star")
            return self.apply_kleene_star(automaton)
    
    def parse_regex(self, expression, current_automaton=None):
        """
        Recursively parse regular expression and build corresponding NFA.
        
        Args:
            expression: Remaining expression to parse
            current_automaton: Automaton built so far (None at start)
            
        Returns:
            dict: Complete NFA for the expression
        """
        i = 0
        while i < len(expression):
            char = expression[i]
            
            if char == '(':
                # Find matching closing parenthesis
                depth = 1
                j = i + 1
                while j < len(expression) and depth > 0:
                    if expression[j] == '(':
                        depth += 1
                    elif expression[j] == ')':
                        depth -= 1
                    j += 1
                
                if depth > 0:
                    raise ValueError("Unmatched parentheses in regular expression")
                
                # Extract subexpression inside parentheses
                subexpr = expression[i+1:j-1]
                
                # Recursively parse subexpression
                sub_automaton = self.parse_regex(subexpr)
                
                # Check for exponent operation after parentheses
                if j < len(expression) and expression[j] == '^':
                    # Find the exponent value
                    exponent_end = j + 1
                    while exponent_end < len(expression) and (expression[exponent_end].isdigit() or expression[exponent_end] == '*'):
                        exponent_end += 1
                    
                    power = expression[j+1:exponent_end]
                    sub_automaton = self.apply_exponent(sub_automaton, power)
                    j = exponent_end
                
                # Combine with current automaton
                if current_automaton is None:
                    current_automaton = sub_automaton
                else:
                    current_automaton = self.concatenate_automata(current_automaton, sub_automaton)
                
                i = j
                
            elif char == '+':
                # Union operation - parse right side and combine
                right_automaton = self.parse_regex(expression[i+1:])
                if current_automaton is None:
                    raise ValueError("Union operator without left operand")
                
                return self.union_automata(current_automaton, right_automaton)
                
            elif char == '^':
                # Exponent operation - should be handled in parentheses case
                raise ValueError("Exponent operator in unexpected position")
                
            elif char in self.alphabet or char == 'λ':
                # Single character
                char_automaton = self.build_character_automaton(char)
                
                if current_automaton is None:
                    current_automaton = char_automaton
                else:
                    current_automaton = self.concatenate_automata(current_automaton, char_automaton)
                
                i += 1
                
            else:
                raise ValueError(f"Invalid character in regular expression: '{char}'")
        
        return current_automaton
    
    def write_output_file(self, nfa, filename):
        """
        Write the NFA to output file in specified format.
        
        Args:
            nfa: The NFA to output
            filename: Output file path
        """
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                # Line 1: Alphabet
                file.write(' '.join(self.alphabet) + '\n')
                
                # Line 2: States
                file.write(' '.join(nfa['states']) + '\n')
                
                # Line 3: Start states
                file.write(' '.join(nfa['start_states']) + '\n')
                
                # Line 4: Accept states
                file.write(' '.join(nfa['accept_states']) + '\n')
                
                # Remaining lines: Transitions
                for transition in nfa['transitions']:
                    file.write(' '.join(transition) + '\n')
                    
            print(f"NFA successfully written to {filename}")
            
        except Exception as e:
            print(f"Error writing output file: {e}")
    
    def process_regex(self, input_file, output_file):
        """
        Main method to process regular expression conversion.
        
        Args:
            input_file: Path to input file
            output_file: Path to output file
        """
        # Read and parse input
        self.alphabet, regex = self.read_input_file(input_file)
        
        if not self.alphabet or not regex:
            print("Failed to read valid input")
            return
        
        print(f"Alphabet: {self.alphabet}")
        print(f"Regular Expression: {regex}")
        
        try:
            # Parse regex and build NFA
            nfa = self.parse_regex(regex)
            
            # Write output
            self.write_output_file(nfa, output_file)
            
            # Print summary
            print(f"Generated NFA with {len(nfa['states'])} states")
            print(f"Start states: {nfa['start_states']}")
            print(f"Accept states: {nfa['accept_states']}")
            print(f"Transitions: {len(nfa['transitions'])} rules")
            
        except Exception as e:
            print(f"Error processing regular expression: {e}")

# Main execution
if __name__ == "__main__":
    # Create NFA builder instance
    builder = NFABuilder()
    
    # Process the regular expression
    builder.process_regex('RE_Input_3.txt', 'NFA_Output_2.txt')