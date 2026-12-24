# strings_lab.py - experiments with strings
text = " blue PEN "
print(len(text))
print(text.strip())
print(text.strip().upper())
print(text.strip().title())
word = "Notebook"
print(word[0])
print(word[-1])
print(word[:3])
print(word[3:])
print(word[2:6])
print(word.upper()[:3])
print("Blue Pen".replace(" ", ""))
print("Blue Pen".replace(" ", "").isalpha())
print("Pen2".isalpha())
print("7".zfill(3))
print(" INVOICE ".center(20, "="))