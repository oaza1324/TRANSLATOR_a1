import asyncio
from my_translator.module1 import TransLate, LangDetect

async def main():
    text = "Добрий день, Андрію!"
    print("--- Тест Module 1 (Асинхронний) ---")
    print("Переклад:", await TransLate(text, "uk", "en"))
    print("Визначення мови:", await LangDetect(text, "all"))

if __name__ == "__main__":
    asyncio.run(main())