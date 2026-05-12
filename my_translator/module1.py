import asyncio
from googletrans import Translator

translator = Translator()

async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        res = await translator.translate(text, src=scr, dest=dest)
        return res.text
    except Exception as e:
        return f"Помилка: {e}"

async def LangDetect(text: str, set: str = "all") -> str:
    try:
        res = await translator.detect(text)
        if set == "lang": return res.lang
        if set == "confidence": return str(res.confidence)
        return f"Мова: {res.lang}, Довіра: {res.confidence}"
    except Exception as e:
        return f"Помилка: {e}"

def CodeLang(lang: str) -> str:
    from googletrans import LANGUAGES
    if lang in LANGUAGES: return LANGUAGES[lang] # якщо ввели код
    for code, name in LANGUAGES.items():
        if name.lower() == lang.lower(): return code # якщо ввели назву
    return "Помилка: мову не знайдено"
async def LanguageList(out: str = "screen", text: str = None) -> str:
    from googletrans import LANGUAGES
    try:
        # Формуємо заголовок таблиці згідно з п. 33
        header = f"{'N':<5} {'Language':<25} {'ISO-639 code':<15}"
        if text:
            header += f" {'Text':<30}"
        
        table_lines = [header, "-" * len(header)]
        
        # Перебираємо мови (для швидкості демонстрації можна обмежити, наприклад, першими 10)
        for i, (code, name) in enumerate(LANGUAGES.items(), 1):
            line = f"{i:<5} {name:<25} {code:<15}"
            if text:
                # Використовуємо нашу асинхронну функцію TransLate
                translated = await TransLate(text, "auto", code)
                line += f" {translated}"
            table_lines.append(line)
            if i >= 10: break # Обмеження для зручності скріншота
            
        result_text = "\n".join(table_lines)
        
        if out == "screen":
            print(result_text)
        elif out == "file":
            with open("languages_report.txt", "w", encoding="utf-8") as f:
                f.write(result_text)
        
        return "Ok"
    except Exception as e:
        return f"Помилка: {e}"