from random import randint
prior=['6','7','8','9','10','J','Q','K','A']
m='♠♥♦♣'
cards=[]
for i in range(len(m)):
    for j in range(len(prior)):
        card=m[i]+prior[j]
        cards.append(card)
print(cards)
print(randint(6,9))
for i in range(randint(50,60)):
    ifrom=randint(0,len(cards)-1)
    ito=randint(0,len(cards)-1)
    temp=cards[ifrom]
    cards[ifrom]=cards[ito]
    cards[ito]=temp
print(cards)
