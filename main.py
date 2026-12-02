"""Entry for make.fun bounty "The Houseplant's Complaint, One Line".
Entry text (revised v2): Day seven, no water, and I'm wilting — please, even a sip before I become decorative potpourri.
Limit: 20 words. No trailing newline is written.
"""
import os
ENTRY = "Day seven, no water, and I'm wilting — please, even a sip before I become decorative potpourri."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
