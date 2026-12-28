# tokenizer.py / sfranks / 28 décembre 2026

import re

def tokenize(code):
    tokens = []
    TOKENS = [
        ("NUMBER", r'\d+'),
        ("STRING", r'"[^"]*"'),
        ("WORD", r'[A-Za-z_]\w*'),
        ("SYMBOL", r'==|::|[=:;()&]'),
        ("SPACE", r'\s+'),
        ("ERROR", r'.')
    ]

    pattern = "|".join(f"(?P<{name}>{regex})" for name, regex in TOKENS)
    for match in re.finditer(pattern, code):
        if match.lastgroup == "SPACE":
            continue
        tokens.append(match.group())

    return tokens 