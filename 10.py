def slice_text(text, start=None, end=None, step=1):
    if not isinstance(text, str):
        return "Ошибка: неверный тип аргумента"
    if start is not None and (not isinstance(start, int) or isinstance(start, bool)):
        return "Ошибка: неверный тип аргумента"
    if end is not None and (not isinstance(end, int) or isinstance(end, bool)):
        return "Ошибка: неверный тип аргумента"
    if not isinstance(step, int) or isinstance(step, bool):
        return "Ошибка: неверный тип аргумента"
    
    return text[start:end:step]

print(slice_text("Программирование"))                  # Программирование
print(slice_text("Программирование", 0, 9))            # Программи
print(slice_text("Программирование", step=-1))         # еинавориммаргорП
print(slice_text("Программирование", 3, 12, 2))        # гамрв
print(slice_text(12345, 0, 3))                         # Ошибка: неверный тип аргумента