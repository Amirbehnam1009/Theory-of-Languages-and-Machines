f = open("NFA_input_2.txt","r")
lines = f.readlines()

#Reading the alphabet, nfa states, the starting nfa state and also the final states of nfa
Alphabet = lines[0].rstrip().split()
States_Of_Nfa = lines[1].rstrip().split()
Starting_State_Of_Nfa = lines[2].rstrip()
Final_States_Of_Nfa = lines[3].rstrip().split()
Nfa_Delta = []
for line in lines[4:]:
    transition = line.rstrip().split()
    Nfa_Delta.append(transition)
f.close()


#Getting The Next Possible State
def Getting_The_Next_State(Current_State, move):
    All_Possible_States = []
    for state in Nfa_Delta:
        if state[0] == Current_State and state[1] == move:
            All_Possible_States.append(state[2])
    if len(All_Possible_States) == 0:
        return None
    else:
        return All_Possible_States

#In this function we find the lambda closure for the current and given state
def Finding_Lambda_Closure(state):
    States__Related_To_Lambda = [state]
    array = [state]
    while len(array) != 0:

        next_states = Getting_The_Next_State(array[0], 'Î»')
        if next_states is not None:
            for state in next_states:
                if state not in States__Related_To_Lambda:
                    States__Related_To_Lambda.append(state)
                    array.append(state)
        array.pop(0)
    return States__Related_To_Lambda


#This Code Returns The Next Nfa State Without Lambda By thwarting Lambda
def Next_State_Lambda_Free(Current_State,move):
    All_Possible_States = []
    Lambda_Closure = Finding_Lambda_Closure(Current_State)
    array_for_states = []
    for state in Lambda_Closure:
        next_states = Getting_The_Next_State(state, move)
        if next_states is not None:
            for s in next_states:
                if s not in array_for_states:
                    array_for_states.append(s)
    for state in array_for_states:
        array_for_states = Finding_Lambda_Closure(state)
        if array_for_states is not None:
            for s in array_for_states:
                if s not in All_Possible_States:
                    All_Possible_States.append(s)

    if len(All_Possible_States) != 0:
        return All_Possible_States
    else:
        return None

# NFA To Dfa Without Lambda Transition
Starting_State_Of_Dfa = Finding_Lambda_Closure(Starting_State_Of_Nfa)
Starting_State_Of_Dfa.sort()
Dfa_Delta = []
Final_States_Of_Dfa = []
States_Of_Dfa = [Starting_State_Of_Dfa]

for finalstate in Final_States_Of_Nfa :
    if finalstate in Starting_State_Of_Dfa:
        Final_States_Of_Dfa.append(Starting_State_Of_Dfa)

Remaining_States = [Starting_State_Of_Dfa]
array = [Starting_State_Of_Dfa]

while len(Remaining_States) != 0 :
    for Letter in Alphabet:
        states = []
        for Remaining_state in Remaining_States[0]:

            Next_States = Next_State_Lambda_Free(Remaining_state,Letter)
            if Next_States is not None:
                for Next_State in Next_States:
                    if Next_State not in states:
                        states.append(Next_State)

        if len(states) != 0:
            Dfa_Delta.append([Remaining_States[0], Letter, states])
            states.sort()

            if states not in States_Of_Dfa:
                States_Of_Dfa.append(states)
                Remaining_States.append(states)

            for Final_State in Final_States_Of_Nfa:
                if (Final_State in states) and (states not in Final_States_Of_Dfa):
                    Final_States_Of_Dfa.append(states)
        else:
            Dfa_Delta.append([Remaining_States[0], Letter, 'trap'])
    Remaining_States.pop(0)

#Printing The Variables

with open("DFA_Output_2.txt", "w+") as f:
    f.write(" ".join(Alphabet) + "\n")
    f.write(" ".join("".join(list(st)) for st in States_Of_Dfa) + "\n")
    f.write("".join(list(Starting_State_Of_Dfa)) + "\n")
    f.write(" ".join("".join(list(fs)) for fs in Final_States_Of_Dfa) + "\n")
    for state in Dfa_Delta:
        f.write(f"{''.join(list(state[0]))} {state[1]} {''.join(list(state[2]))}\n")        