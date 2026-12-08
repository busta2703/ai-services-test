Python
def srednia(liczby):
    if not liczby:
        raise ValueError("Nie można obliczyć średniej z pustej listy")
    return sum(liczby) / len(liczby)

def dziel(a, b):
    if b == 0:
        raise ValueError("Nie można dzielić przez zero")
    return a / b

print(srednia([10, 20, 30]))
