from deep_translator import GoogleTranslator
from langdetect import detect

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        # 'auto' в deep_translator працює за замовчуванням
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e:
        return str(e)

def LangDetect(text: str, set: str = "lang") -> str:
    try:
        res = detect(text)
        return res # langdetect зазвичай повертає тільки код мови
    except Exception as e:
        return str(e)

def CodeLang(lang: str) -> str:
    from googletrans import LANGUAGES
    if lang in LANGUAGES: return LANGUAGES[lang]
    for code, name in LANGUAGES.items():
        if name.lower() == lang.lower(): return code
    return "Error: Language not found"

def LanguageList(out: str = "screen", text: str = None) -> str:
    from googletrans import LANGUAGES
    try:
        header = f"{'N':<3} {'Language':<15} {'ISO-639 code':<10}"
        if text: header += f" {'Text':<20}"
        print(header)
        print("-" * len(header))
        
        for i, (code, name) in enumerate(list(LANGUAGES.items())[:10], 1): # Обмежив до 10 для тесту
            line = f"{i:<3} {name:<15} {code:<10}"
            if text:
                trans = TransLate(text, "auto", code)
                line += f" {trans}"
            print(line)
        return "Ok"
    except Exception as e:
        return str(e)