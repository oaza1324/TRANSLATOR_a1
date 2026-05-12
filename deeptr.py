from my_translator.module3 import TransLate, LangDetect

def main():
    print("--- Тест Module 3 (Deep Translator) ---")
    text = "Python - це круто"
    print("Переклад:", TransLate(text, "uk", "fr"))
    print("Код мови:", LangDetect(text, "lang"))

if __name__ == "__main__":
    main()