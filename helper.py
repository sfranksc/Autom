# helper.py / sfranks / 28 décembre 2026

def error(msg):
    print(f"\033[41;97m ERROR \033[0m {msg}")

def warning(msg):
    print(f"\033[43;30m WARNING \033[0m {msg}")

def info(msg):
    print(f"\033[44;97m INFO \033[0m {msg}")
