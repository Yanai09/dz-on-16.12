def decorate(text, symbol="*", length=20):
    if len(text) >= length:
        return text
    vsego_otstup = length - len(text)
    leviy_otstup = vsego_otstup // 2
    praviy_otstup = vsego_otstup - leviy_otstup
    return (symbol * leviy_otstup) + text + (symbol * praviy_otstup)
print(decorate("PYTHON"))