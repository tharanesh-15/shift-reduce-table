
parsing_table = {
    (0, 'id'): ('S', 5),
    (0, '('): ('S', 4),
    (1, '+'): ('S', 6),
    (1, '$'): ('ACC',),
    (2, '+'): ('R', 2),  
    (2, '*'): ('S', 7),
    (2, ')'): ('R', 2),
    (2, '$'): ('R', 2),
    (3, '+'): ('R', 4), 
    (3, '*'): ('R', 4),
    (3, ')'): ('R', 4),
    (3, '$'): ('R', 4),
    (4, 'id'): ('S', 5),
    (4, '('): ('S', 4),
    (5, '+'): ('R', 4),
    (5, '*'): ('R', 4),
    (5, ')'): ('R', 4),
    (5, '$'): ('R', 4),
    (6, 'id'): ('S', 5),
    (6, '('): ('S', 4),
    (7, 'id'): ('S', 5),
    (7, '('): ('S', 4),
    (8, '+'): ('S', 6),
    (8, ')'): ('S', 11),
    (9, '+'): ('R', 1),  
    (9, '*'): ('S', 7),
    (9, ')'): ('R', 1),
    (9, '$'): ('R', 1),
    (10, '+'): ('R', 3),  
    (10, '*'): ('R', 3),
    (10, ')'): ('R', 3),
    (10, '$'): ('R', 3),
}


goto_table = {
    (0, 'E'): 1,
    (4, 'E'): 8,
    (6, 'E'): 9,
    (7, 'E'): 10,
}


productions = {
    1: ('E', ['E', '+', 'E']),
    2: ('E', ['E', '*', 'E']),
    3: ('E', ['(', 'E', ')']),
    4: ('E', ['id']),
}

def shift_reduce_parser(tokens):
    stack = [0]
    tokens.append('$')
    i = 0

    print(f"{'Stack':<20}{'Input':<20}{'Action'}")

    while True:
        state = stack[-1]
        current_token = tokens[i]

        action = parsing_table.get((state, current_token))

        if not action:
            print("Error: Invalid syntax")
            return False

        if action[0] == 'S':  
            stack.append(current_token)
            stack.append(action[1])
            i += 1
            print(f"{str(stack):<20}{str(tokens[i:]):<20}Shift")

        elif action[0] == 'R':  
            prod_num = action[1]
            lhs, rhs = productions[prod_num]

           
            for _ in range(len(rhs) * 2):
                stack.pop()

            state = stack[-1]
            stack.append(lhs)
            stack.append(goto_table[(state, lhs)])

            print(f"{str(stack):<20}{str(tokens[i:]):<20}Reduce by {lhs} -> {' '.join(rhs)}")

        elif action[0] == 'ACC':
            print("String Accepted!")
            return True



input_string = "id + id * id"
tokens = input_string.split()

shift_reduce_parser(tokens)