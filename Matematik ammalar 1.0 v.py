import random

print("Matematik misollar yechishga xush kelibsiz!")
number = 0
togri_javob=0
while number < 10:  # 10 ta misol uchun
    a = random.randint(1, 50)
    b = random.randint(1, 50)
    amal = random.choice(['+', '-', '*', '/'])
    
    if amal == '+':
        javob = a + b
    elif amal == '-':
        javob = a - b
    elif amal == '*':
        javob = a * b
    else:
        b = random.randint(1, 10)  # 0 ga bo'lishdan qochish
        a = b * random.randint(1, 10)
        javob = a // b
    
    print(f"\nSavol {number+1}: {a} {amal} {b} = ?")
    
    try:
        f_javob = int(input("Javobingiz: "))
        if f_javob == javob:
            print("To'g'ri! ✅")
        else:
            print(f"Noto'g'ri! ❌ To'g'ri javob: {javob}")
        if f_javob==javob:
            togri_javob+=1
    except ValueError:
        print("Iltimos, butun son kiriting!")
    
    number += 1  # Hisoblovchini oshirish

print(f"\nDastur yakunlandi! 10 ta misoldan {togri_javob} ta yechdingiz.")