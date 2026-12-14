"""kesuc: compact net utility for mx priority (python)"""
import sys

def run(args: list[str]) -> int:
    print("kesuc: mx-priority ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
