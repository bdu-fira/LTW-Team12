import re

def check_brackets(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()
    stack = []
    pairs = {'{':'}', '[':']', '(':')'}
    reverse_pairs = {v: k for k, v in pairs.items()}
    lines = text.split('\n')
    
    for i, line in enumerate(lines):
        line = re.sub(r'//.*', '', line)
        line = re.sub(r'\".*?\"', '""', line)
        line = re.sub(r'\'.*?\'', "''", line)
        line = re.sub(r'\`.*?\`', "``", line)
        
        for j, char in enumerate(line):
            if char in pairs:
                stack.append((char, i+1, j+1))
            elif char in reverse_pairs:
                if not stack:
                    print(f'Unmatched closing bracket {char} at line {i+1}, col {j+1}')
                    return
                top_char, top_line, top_col = stack.pop()
                if top_char != reverse_pairs[char]:
                    print(f'Mismatched closing bracket {char} at line {i+1}, col {j+1}. Expected {pairs[top_char]} to match {top_char} from line {top_line}')
                    return
    if stack:
        print(f'Unmatched opening bracket {stack[-1][0]} at line {stack[-1][1]}, col {stack[-1][2]}')
        return
    print('Brackets match nicely (heuristic)!')

check_brackets('temp_script.js')
