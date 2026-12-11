import random 

coin = random.choice(["head","tails"])
number = random.randint(1,10)

print(coin)
print(number)

cards = ["jack", "king", "queen", "ace"]
random.shuffle(cards)
for card in cards:
    print(card)