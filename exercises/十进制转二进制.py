def trans(a: int) -> int:
    t = 0
    i = 1
    while a != 0:
        b = a % 2
        t += b * i
        a = a // 2
        i *= 10

    return t


a = int(input())
print(trans(a))
