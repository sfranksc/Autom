# tokenizer.py / sfranks / 28 décembre 2026

import re
from helper import error

def tokenize(code):
    line = 1
    tokens = []
    TOKENS = [
        ("NUMBER", r'\d+'),
        ("STRING", r'"[^"\n]*"'),
        ("WORD", r'[A-Za-z_]\w*'),
        ("SYMBOL", r'==|::|[=+,:;()&]'),
        ("NEWLINE", r'\n'),
        ("SPACE", r'[^\S|\n]+'),
        ("ERROR", r'.')
    ]

    pattern = "|".join(f"(?P<{name}>{regex})" for name, regex in TOKENS)
    for match in re.finditer(pattern, code):
        if match.lastgroup == "NEWLINE":
            line += 1
            continue
        if match.lastgroup == "SPACE":
            continue
        if match.lastgroup == "ERROR":
            error(f"[line {line}] Unknown character: [{match.group()}].")
        tokens.append(match.group())

    return tokens 