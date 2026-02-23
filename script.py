import os
from datetime import datetime

# --- НАСТРОЙКИ ---
PROJECT_ROOT = "."  # Текущая директория, где лежит скрипт
OUTPUT_FILE = "project_code_report.md"

# Расширения файлов, которые мы считаем исходным кодом
FILES_TO_INCLUDE = (".py",)

# Директории, которые нужно полностью проигнорировать
DIRS_TO_IGNORE = {
    "__pycache__",
    ".git",
    "build",
    "dist",
    "downloads",
    "logs",
    ".venv",
    "venv",
    "env"
}

# Отдельные файлы, которые нужно проигнорировать
FILES_TO_IGNORE = {
    OUTPUT_FILE,
    "generate_report.py", # Игнорируем сам этот скрипт
    ".gitignore",
}

def generate_code_report():
    """
    Проходит по директории проекта и создает единый Markdown-файл
    со всем исходным кодом для анализа нейросетями.
    """
    print(f"Начало сбора кода из директории '{os.path.abspath(PROJECT_ROOT)}'...")
    
    # Открываем выходной файл для записи
    with open(OUTPUT_FILE, "w", encoding="utf-8") as md_file:
        
        # Записываем заголовок
        report_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        md_file.write(f"# Отчет по исходному коду проекта 'client-server-app'\n")
        md_file.write(f"_Сгенерировано: {report_date}_\n\n")
        
        # Проходим по всем файлам и папкам в проекте
        for root, dirs, files in os.walk(PROJECT_ROOT, topdown=True):
            
            # Исключаем ненужные директории из дальнейшего обхода
            dirs[:] = [d for d in dirs if d not in DIRS_TO_IGNORE]
            
            # Сортируем файлы для консистентного порядка
            for filename in sorted(files):
                
                # Проверяем, подходит ли файл по расширению и не находится ли в списке игнорируемых
                if filename.endswith(FILES_TO_INCLUDE) and filename not in FILES_TO_IGNORE:
                    file_path = os.path.join(root, filename)
                    
                    # Используем относительный путь для чистоты
                    relative_path = os.path.relpath(file_path, PROJECT_ROOT)
                    
                    print(f"  -> Добавляется файл: {relative_path}")
                    
                    # Записываем разделитель и заголовок с путем к файлу
                    md_file.write(f"---\n\n")
                    md_file.write(f"## Файл: `{relative_path}`\n\n")
                    
                    # Определяем язык для подсветки синтаксиса
                    lang = "python" # В будущем можно расширить
                    md_file.write(f"```{lang}\n")
                    
                    # Читаем и записываем содержимое файла
                    try:
                        with open(file_path, "r", encoding="utf-8") as code_file:
                            content = code_file.read()
                            md_file.write(content)
                    except Exception as e:
                        md_file.write(f"\n# Ошибка чтения файла: {e}\n")
                    
                    md_file.write(f"\n```\n\n")
    
    print("-" * 20)
    print(f"Отчет успешно создан! Результат в файле: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_code_report()