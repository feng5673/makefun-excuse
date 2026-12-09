"""The funniest excuse for missing a deadline, in a single sentence."""
import os
# The excuse itself is the entry: 127 characters, one line, no extra output.
RULE = "Sorry I missed the deadline — my cat sat on the deploy button, and for once the outage was not my code, it was his career move."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
if __name__ == "__main__":
    main()
