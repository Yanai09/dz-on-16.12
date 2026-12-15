def hello(name, greeting="Здравствуйте", punctuation="!"):
    print(f"{greeting}, {name}{punctuation}")
hello("Алексей")
hello("Алексей", "Добрый день")
hello("Алексей", greeting="Привет", punctuation="...")