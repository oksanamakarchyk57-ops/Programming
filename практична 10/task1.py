from pathlib import Path

cwd = Path.cwd()
script = Path(__file__).resolve()
script_dir = script.parent
home = Path.home()

print("cwd:        ", cwd)
print("script:     ", script)
print("script dir: ", script_dir)
print("home:       ", home)

for folder in ["data", "reports", "backups"]:
    (script_dir / folder).mkdir(exist_ok=True)

profile = script_dir / "data" / "profile.txt"

profile.write_text(
    "name: Oksana\n"
    "surname: Makarchyk\n"
    "group: I-23\n"
    "year: 2008\n"
    "language: Python\n",
    encoding="utf-8"
)

print("\nprofile path:", profile.resolve())
print("relative:   ", profile.relative_to(script_dir))
print("name:       ", profile.name)
print("stem:       ", profile.stem)
print("suffix:     ", profile.suffix)
print("parent:     ", profile.parent.name)
print("size:       ", profile.stat().st_size, "bytes")

print("\nproject tree:")

for folder in sorted(script_dir.iterdir()):
    if folder.is_dir():
        print("  " + folder.name + "/")

        for file in sorted(folder.iterdir()):
            if file.is_file():
                print("    " + file.name)
