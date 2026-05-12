import sys
from googletrans import Translator

# Перевірка версії Python (п. 39)
def check_python_version():
    if sys.version_info >= (3, 13):
        print("Помилка: Версія Python 3.13 або вище не підтримується модулем gtrans3.")
        return False
    return True

translator = Translator()

def TransLate(text: str, scr: str, dest: str) -> str:
    if not check_python_version(): return "Помилка версії"
    try:
        res = translator.translate(text, src=scr, dest=dest)
        return res.text
    except Exception as e:
        return str(e)

def LangDetect(text: str, set: str = "all") -> str:
    if not check_python_version(): return "Помилка версії"
    try:
        res = translator.detect(text)
        if set == "lang": return res.lang
        if set == "confidence": return str(res.confidence)
        return f"Мова: {res.lang}, Довіра: {res.confidence}"
    except Exception as e:
        return str(e)

def CodeLang(lang: str) -> str:
    if not check_python_version(): return "Помилка версії"
    from googletrans import LANGUAGES
    if lang in LANGUAGES: return LANGUAGES[lang]
    for code, name in LANGUAGES.items():
        if name.lower() == lang.lower(): return code
    return "Помилка: мову не знайдено"

def LanguageList(out: str = "screen", text: str = None) -> str:
    if not check_python_version(): return "Помилка версії"
    from googletrans import LANGUAGES
    try:
        header = f"{'N':<5} {'Language':<25} {'ISO-639 code':<15}"
        if text: header += f" {'Text':<30}"
        
        result_lines = [header, "-" * len(header)]
        for i, (code, name) in enumerate(list(LANGUAGES.items())[:10], 1):
            line = f"{i:<5} {name:<25} {code:<15}"
            if text:
                trans = TransLate(text, "auto", code)
                line += f" {trans}"
            result_lines.append(line)
            
        output = "\n".join(result_lines)
        if out == "screen":
            print(output)
        else:
            with open("lang_module2.txt", "w", encoding="utf-8") as f:
                f.write(output)
        return "Ok"
    except Exception as e:
        return str(e)
