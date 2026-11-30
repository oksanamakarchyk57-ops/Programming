
from pathlib import Path


def list_files(directory):
    """
    Повертає список файлів у вказаній директорії.

    Параметр:
        directory — шлях до директорії.

    Результат:
        Список назв файлів.
    """
    path = Path(directory)
    return [file.name for file in path.iterdir() if file.is_file()]


def find_files(directory, substring):
    """
    Знаходить файли, у назві яких є вказаний підрядок.

    Параметри:
        directory — шлях до директорії.
        substring — текст для пошуку.

    Результат:
        Список знайдених файлів.
    """
    path = Path(directory)
    return [
        file.name for file in path.iterdir()
        if file.is_file() and substring in file.name
    ]


def create_file(path, text):
    """
    Створює файл із переданим текстом.

    Параметри:
        path — шлях до нового файлу.
        text — текст для запису.

    Результат:
        Шлях до створеного файлу.
    """
    file = Path(path)
    file.write_text(text, encoding="utf-8")
    return file


if __name__ == "__main__":
    folder = Path(__file__).parent

    print("Файли в директорії:")
    print(list_files(folder))

    print("Пошук файлів:")
    print(find_files(folder, "files"))
