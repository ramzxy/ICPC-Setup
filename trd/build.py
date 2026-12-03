from pathlib import Path
from itertools import groupby
import argparse
import json
import subprocess

parser = argparse.ArgumentParser(description="Build the reference document.")
parser.add_argument("--generate-only", action="store_true")
args = parser.parse_args()

trd = Path(__file__).resolve().parent
library = trd / "library"
entries = sorted(library.rglob("*.typ"), key=lambda p: (p.parent, p.name))
with (trd / "library.generated.typ").open("w", encoding="utf-8") as output:
    output.write("#let references(entry) = [\n")
    for folder, files in groupby(entries, key=lambda p: p.parent):
        topic = " / ".join(p.replace("-", " ").replace("_", " ").title()
                           for p in folder.relative_to(library).parts)
        if topic:
            output.write("#heading(" + json.dumps(topic) + ")\n")
        output.write("#[\n#set heading(offset: 1)\n")
        for path in files:
            output.write("#entry(include " + json.dumps("/" + path.relative_to(trd).as_posix()) + ")\n")
        output.write("]\n")
    output.write("]\n")

if not args.generate_only:
    subprocess.run(["typst", "compile", "--root", str(trd),
                    str(trd / "main.typ"), str(trd / "team-reference.pdf")], check=True)
