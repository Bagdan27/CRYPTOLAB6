
print("Аудиторне завдання (Варіант 1)")


# Вихідні дані
e = 3  # Експонента
N1 = 7171  # 1 модуль
N2 = 10057  # 2 модуль
N3 = 7729  # 3 модуль

# Шифротексти
c1 = 5390
c2 = 3219
c3 = 5448

alphabet = {
    10: 'А', 11: 'Б', 12: 'В', 13: 'Г', 14: 'Д', 15: 'Е', 16: 'Ж', 17: 'З',
    18: 'И', 19: 'Й', 20: 'К', 21: 'Л', 22: 'М', 23: 'Н', 24: 'О', 25: 'П',
    26: 'Р', 27: 'С', 28: 'Т', 29: 'У', 30: 'Ф', 31: 'Х', 32: 'Ц', 33: 'Ч',
    34: 'Ш', 35: 'Щ', 36: 'Ъ', 37: 'Ы', 38: 'Ь', 39: 'Э', 40: 'Ю', 41: 'Я'
}

print(f"\nВихідні дані:")
print(f"Експонента e = {e}")
print(f"Модулі: N1 = {N1}, N2 = {N2}, N3 = {N3}")
print(f"Шифротексти: c1 = {c1}, c2 = {c2}, c3 = {c3}")

# Система порівнянь
print(f"\nСистема порівнянь:")
print(f"m^{e} ≡ {c1} (mod {N1})")
print(f"m^{e} ≡ {c2} (mod {N2})")
print(f"m^{e} ≡ {c3} (mod {N3})")


M0 = N1 * N2 * N3
print(f"\nЗагальний модуль:")
print(f"M0 = N1 × N2 × N3 = {N1} × {N2} × {N3} = {M0}")

# Часткові модулі
m1 = N2 * N3
m2 = N1 * N3
m3 = N1 * N2
print(f"\nЧасткові модулі:")
print(f"m1 = N2 × N3 = {N2} × {N3} = {m1}")
print(f"m2 = N1 × N3 = {N1} × {N3} = {m2}")
print(f"m3 = N1 × N2 = {N1} × {N2} = {m3}")

#Мультиплікативно зворотні елементи
def extended_gcd(a, b):
    """Розширений алгоритм Евкліда"""
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def mod_inverse(a, m):
    """Знаходження мультиплікативно зворотного елемента"""
    gcd, x, _ = extended_gcd(a % m, m)
    if gcd != 1:
        raise ValueError("Зворотний елемент не існує")
    return (x % m + m) % m

n1 = mod_inverse(m1, N1)
n2 = mod_inverse(m2, N2)
n3 = mod_inverse(m3, N3)

print(f"\nМультиплікативно зворотні елементи:")
print(f"n1 = m1^(-1) mod N1 = {m1}^(-1) mod {N1} = {n1}")
print(f"n2 = m2^(-1) mod N2 = {m2}^(-1) mod {N2} = {n2}")
print(f"n3 = m3^(-1) mod N3 = {m3}^(-1) mod {N3} = {n3}")

#Перевірка
print(f"\nПеревірка:")
print(f"(m1 × n1) mod N1 = ({m1} × {n1}) mod {N1} = {(m1 * n1) % N1}")
print(f"(m2 × n2) mod N2 = ({m2} × {n2}) mod {N2} = {(m2 * n2) % N2}")
print(f"(m3 × n3) mod N3 = ({m3} × {n3}) mod {N3} = {(m3 * n3) % N3}")

# теорема  про залишки
S = c1 * n1 * m1 + c2 * n2 * m2 + c3 * n3 * m3
x_cubed = S % M0

print(f"\nЗастосування Китайської теореми:")
print(f"S = c1×n1×m1 + c2×n2×m2 + c3×n3×m3")
print(f"S = {c1}×{n1}×{m1} + {c2}×{n2}×{m2} + {c3}×{n3}×{m3}")
print(f"S = {S}")
print(f"m^3 = S mod M0 = {S} mod {M0} = {x_cubed}")

# Знаходження вихідного повідомлення
def cube_root(n):
    """Знаходження кубічного кореня цілого числа"""
    low, high = 0, n
    while low <= high:
        mid = (low + high) // 2
        cube = mid ** 3
        if cube == n:
            return mid
        elif cube < n:
            low = mid + 1
        else:
            high = mid - 1
    return high

m = cube_root(x_cubed)
print(f"\nВихідне повідомлення (число):")
print(f"m = ∛(m^3) = ∛{x_cubed} = {m}")

# Перевірка
print(f"\nПеревірка: m^3 = {m}^3 = {m**3}")
print(f"Збігається з m^3 mod M0: {m**3 == x_cubed}")

# Декодування
message = ""
temp = m
digits = []
while temp > 0:
    digits.append(temp % 100)
    temp //= 100
digits.reverse()

print(f"\nДекодування:")
print(f"Розбиття числа {m} на двозначні коди: {digits}")

for code in digits:
    if code in alphabet:
        message += alphabet[code]
        print(f"  {code} → {alphabet[code]}")
    else:
        print(f"  {code} → невідомий код")

print(f"\nВихідне повідомлення: {message}")




print("Домашнє завдання (Варіант 1)")


# Вихідні дані 1 варіант
e_home = 3
N1_home = 1947331
N2_home = 1778893
N3_home = 9352657


ciphertexts = [
    [1279865, 1471666, 2955010],
    [1212056, 931292, 6727181],#повторюється
    [206230, 73316, 1799352],
    [206230, 73316, 1799352],# дублікат
    [1736174, 255756, 6455962],
    [727681, 1773833, 6599463],
    [1427589, 21096, 8862704],
    [330708, 723696, 4282500],
    [1212056, 931292, 6727181],#повторюється
    [1787320, 43951, 5327773],
    [1736174, 255756, 6455962],
    [1004362, 460647, 5340152]
]

print(f"\nВихідні дані:")
print(f"Експонента e = {e_home}")
print(f"Модулі: N1 = {N1_home}, N2 = {N2_home}, N3 = {N3_home}")
print(f"Кількість шифротекстів: {len(ciphertexts)}")


M0_home = N1_home * N2_home * N3_home
print(f"\nЗагальний модуль M0 = {M0_home}")

m1_home = N2_home * N3_home
m2_home = N1_home * N3_home
m3_home = N1_home * N2_home

print(f"\nЧасткові модулі:")
print(f"m1 = {m1_home}")
print(f"m2 = {m2_home}")
print(f"m3 = {m3_home}")

n1_home = mod_inverse(m1_home, N1_home)
n2_home = mod_inverse(m2_home, N2_home)
n3_home = mod_inverse(m3_home, N3_home)

print(f"\nЗворотні елементи:")
print(f"n1 = {n1_home}")
print(f"n2 = {n2_home}")
print(f"n3 = {n3_home}")


print(f"\nДешифрування повідомлення:")
decoded_message = ""

for i, (c1, c2, c3) in enumerate(ciphertexts, 1):
    S = c1 * n1_home * m1_home + c2 * n2_home * m2_home + c3 * n3_home * m3_home
    x_cubed = S % M0_home
    m_value = cube_root(x_cubed)


    try:
        char = chr(m_value)
        decoded_message += char
        print(f"  Блок {i}: m^3 = {x_cubed}, m = {m_value}, символ = '{char}'")
    except:
        print(f"  Блок {i}: m = {m_value} (помилка декодування)")

print(f"\nРезультат дешифрування :")
print(f"'{decoded_message}'")


print("Завдання виконано")
