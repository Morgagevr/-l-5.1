#8 ülesanne

def is_even(number):
    return number % 2 == 0

print(is_even(8))
print(is_even(7))

#9 ülesanne

def greet(nimi, keel="et"):
    if keel == "et":
        return f"Tere, {nimi}!"
    elif keel == "en":
        return f"Hello, {nimi}!"
    elif keel == "fr":
        return f"Bonjour, {nimi}!"



#13 ülesanne

def unique_elements(items):
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


#14 ülesanne

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


#15 ülesanne

def count_vowels(text):
    vowels = "aeiouõäöü"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count







# Kasutus:

# Ülesanne 8. Paaris või paaritu
print("Kas 8 on paaris?", is_even(8))
print("Kas 7 on paaris?", is_even(7))

# Ülesanne 9. Tervitus
print(greet("Mari"))
print(greet("Mari", "fr"))

# Ülesanne 13. Ainulaadsed elemendid
print("Ainulaadsed arvud:", unique_elements([1, 2, 2, 3, 1]))
print("Ainulaadsed tähed:", unique_elements(["a", "b", "a", "c"]))

# Ülesanne 14. Faktoriaal
print("5 faktoriaal on:", factorial(5))
print("0 faktoriaal on:", factorial(0))

# Ülesanne 15. Täishäälikud
print("Täishäälikuid sõnas 'Programmeerimine':", count_vowels("Programmeerimine"))
print("Täishäälikuid sõnas 'Öötöö':", count_vowels("Öötöö"))


