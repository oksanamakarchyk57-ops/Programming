
from pathlib import Path
import makarchuk_files as files


directory = Path(__file__).parent / "data"

print("Список файлів:")
print(files.list_files(directory))

print("\nЗнайдені файли:")
print(files.find_files(directory, "profile"))

text = """Ім'я: Oksana
Прізвище: Makarchuk
Група: I-23"""

result = files.create_file(
    directory / "makarchuk.txt",
    text
)

print("\nСтворено файл:", result.name)
