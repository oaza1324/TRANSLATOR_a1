from my_translator import module2

def main():
    print("--- Демонстрація Module 2 (googletrans 3.1.0a0) ---")
    
    test_text = "Добрий день, як справи?"
    
    # 1. Тест перекладу
    print(f"\n1. Тест TransLate (на англійську):")
    result = module2.TransLate(test_text, "uk", "en")
    print(f"Результат: {result}")

    # 2. Тест визначення мови
    print(f"\n2. Тест LangDetect:")
    detect = module2.LangDetect(test_text, "all")
    print(f"Результат: {detect}")

    # 3. Тест отримання коду мови
    print(f"\n3. Тест CodeLang (англійська -> код):")
    code = module2.CodeLang("english")
    print(f"Код для 'english': {code}")

    # 4. Тест списку мов
    print(f"\n4. Тест LanguageList (перші 10 мов):")
    module2.LanguageList("screen", "Привіт")

if __name__ == "__main__":
    main()