import random
symbols = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
len2 = int (input('Какая длина пароля?'))
passverd = ''
for i in range(len2):
    passverd += random.choice(symbols)
print(passverd)
