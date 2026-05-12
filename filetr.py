import os
import json
import re
from my_translator import module1, module2, module3

def run_file_translation():
    # Завантаження конфігурації
    with open("config.json", "r") as f:
        conf = json.load(f)

    if not os.path.exists(conf['filename']):
        print("Error: File not found")
        return

    with open(conf['filename'], 'r', encoding='utf-8') as f:
        content = f.read()

    # Статистика файлу
    sentences = re.split(r'(?<=[.!?]) +', content.strip())
    print(f"File: {conf['filename']}")
    print(f"Size: {os.path.getsize(conf['filename'])} bytes")
    print(f"Chars: {len(content)}")
    print(f"Sentences: {len(sentences)}")

    # Обробка речень (обмеження за конфігом)
    to_translate = " ".join(sentences[:conf['max_sentences']])
    
    # Вибір модуля та переклад
    translated = ""
    if conf['module'] == "module1":
        import asyncio
        translated = asyncio.run(module1.TransLate(to_translate, "auto", conf['target_lang']))
    elif conf['module'] == "module2":
        translated = module2.TransLate(to_translate, "auto", conf['target_lang'])
    elif conf['module'] == "module3":
        translated = module3.TransLate(to_translate, "auto", conf['target_lang'])

    # Вивід результату
    if conf['output'] == "screen":
        print(f"Target Lang: {conf['target_lang']}")
        print(f"Result: {translated}")
    else:
        out_name = f"{os.path.splitext(conf['filename'])[0]}_{conf['target_lang']}.txt"
        with open(out_name, "w", encoding="utf-8") as f:
            f.write(translated)
        print("Ok")

if __name__ == "__main__":
    run_file_translation()