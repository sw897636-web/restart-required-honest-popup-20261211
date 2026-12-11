import os

# The honest one-line popup: no snooze, no second chance, just the truth.
LINE = "Restart Required: your unsaved thesis, due at midnight, will be deleted in 60 seconds. There is no 'Remind me later'. There never was."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)

if __name__ == "__main__":
    main()
