def make_id(number, prefix="ID", width=4, separator="-"):
    return f"{prefix}{separator}{number:0{width}d}"
print(make_id(number=7))
print(make_id(number=7, prefix="NUM"))
print(make_id(number=7, separator="--", width=1))