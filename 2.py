# SEND + MORE = MONEY - brute-force solver using permutations
import itertools

def solve_send_more_money():
    letters = ('S', 'E', 'N', 'D', 'M', 'O', 'R', 'Y')  # distinct letters to assign digits to
    digits = '0123456789'

    solutions = []
    for perm in itertools.permutations(digits, len(letters)):
        mapping = dict(zip(letters, perm))

        # Leading letters cannot be zero
        if mapping['S'] == '0' or mapping['M'] == '0':
            continue

        # build numbers
        SEND  = int(mapping['S'] + mapping['E'] + mapping['N'] + mapping['D'])
        MORE  = int(mapping['M'] + mapping['O'] + mapping['R'] + mapping['E'])
        MONEY = int(mapping['M'] + mapping['O'] + mapping['N'] + mapping['E'] + mapping['Y'])

        if SEND + MORE == MONEY:
            solutions.append((mapping, SEND, MORE, MONEY))

    return solutions

if __name__ == "__main__":
    sols = solve_send_more_money()
    if not sols:
        print("No solution found.")
    else:
        for i, (mapping, SEND, MORE, MONEY) in enumerate(sols, start=1):
            print(f"Solution #{i}:")
            print(f"  SEND  = {SEND}")
            print(f"  MORE  = {MORE}")
            print(f"  MONEY = {MONEY}")
            print("  Mapping:")
            for k in sorted(mapping):
                print(f"    {k} = {mapping[k]}")
            print()
