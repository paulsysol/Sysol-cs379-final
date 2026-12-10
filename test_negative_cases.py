import sys
import traceback

from lexer import tokenize
from parser import parse, Declaration, Assignment
from symtable import Environment, check_program
from parameters import Cell, evaluate, assign_through
from run_event import run, handle_error

def check(label: str, condition: bool, failures: list) -> None:
    status = "PASS" if condition else "FAIL"
    print(f"  [{status}] {label}")
    if not condition:
        failures.append(label)

def main() -> int:
    print("Negative error testing")
    source_files = [
        "examples/bad_token.txt",       # not a number - fails in the lexer
        "examples/bad_syntax.txt",      # missing argument - fails in the parser
        "examples/bad_name.txt",        # undefined variable - fails in the symtable
        "examples/duplicate.txt",       # variable already defined - fails in the symtable
        "examples/zero_modulus.txt",    # division by zero - fails in parameters
        "examples/bad_modulus.txt"      # missing modulus - fails in the parser
    ]
    for source in source_files:
        with open(source, "r", encoding="utf-8") as file:
            source_text = file.read()
        try: 
            run(source_text)
        except Exception:
            handle_error(source, sys.exc_info())

if __name__ == "__main__":
    sys.exit(main())
