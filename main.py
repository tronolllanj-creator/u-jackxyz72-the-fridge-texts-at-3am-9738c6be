"""Write the fridge text-message entry to MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LINE = "i saw you grab your roommate's yogurt. he does not know. i am keeping that secret. for now."

content = LINE + chr(10)

if not (1 <= len(content) <= 160 and content.strip() and content.count(chr(10)) == 1):
    raise ValueError("entry content failed validation")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(content)

print("fridge text shipped:", len(LINE), "chars")
print(len(content))