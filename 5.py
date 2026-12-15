def repeat(text, times=1):
    return text * times
print(repeat("ок"))
print(repeat("ок", 3))
print(repeat(times=4, text="ха"))

# При вызове repeat(times=5) возникнет ошибка TypeError: repeat() missing 1 required positional argument: 'text'.
# Это произойдёт потому, что параметр text является обязательным (не имеет значения по умолчанию) и не был передан.