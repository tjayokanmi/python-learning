message = "for the lord is good and his mercy endure forever"
count = {}

for character in message.upper():
    count.setdefault(character,0)
    count[character] = count[character] + 1

print(count)