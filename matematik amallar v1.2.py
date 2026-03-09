import random #sonlarni tasodifiy tanlashda kerak boladi
import math  #ildizga olishda yordami kerak boladi
print("Matematik misollar yechishga xush kelibsiz!")
number = 0 
togri_javob = 0  

# 1-bosqich ni boshlash
while number < 10:
    a = random.randint(1, 10)  #random orqali son tanlash usuli
    b = random.randint(1, 10)
    amal = random.choice(['+', '-', '*', '/']) #bu ham randomga vazifasi oxshash 
    if amal == '+':
        javob = a + b
    elif amal == '-':
        javob = a - b
    elif amal == '*':
        javob = a * b
    else:
        a = b * random.randint(1, 10)
        javob = a // b
    print(f"\nSavol {number+1}: {a} {amal} {b} = ?")
    
    try:
        f_javob = int(input("Javobingiz: "))
        if f_javob == javob:
            print("To'g'ri! ✅")
            togri_javob += 1 #togri javoblarni hisoblab boradi
        else:
            print(f"Noto'g'ri! ❌ To'g'ri javob: {javob}")
    except ValueError:
        print("Iltimos harflar yoki onlik son ko'rinishida javob yozmang\nJavobingiz hisobga olinmaydi")
    number += 1  # Hisoblovchini oshirish vazifasini bajaradi

print(f"\nDastur yakunlandi! 10 ta misoldan {togri_javob} ta yechdingiz.")

if togri_javob < 8:
    print("Siz keyingi bosqichga o'ta olmadingiz\nQayta harakat qilib ko'ring")
else:
    print("Tabriklayman siz 2-bosqichga o'tdingiz")
    
    # 2-bosqich
    number = 0
    togri_javob2 = 0
    
    while number < 10:
        amal = random.choice(['+', '-', '*', '/', '√']) # ildiz qo'shildi
        
        if amal == '√':
            c = random.randint(1, 15) ** 2  # Ildiz ostida to'la kvadrat son
            javob = int(math.sqrt(c))
            print(f"\nSavol {number+1}: √{c} = ?")
        else:
            c = random.randint(20, 70) #random orqali tasodifiy son tanlash
            d = random.randint(20, 70)
            
            if amal == '+':
                javob = c + d
            elif amal == '-':
                javob = c - d
            elif amal == '*':
                javob = c * d
            else:
                c = d * random.randint(1, 10)
                javob = c // d
            
            print(f"\nSavol {number+1}: {c} {amal} {d} = ?")
        
        try:
            f_javob = int(input("Javobingiz: "))
            if f_javob == javob:
                print("To'g'ri! ✅")
                togri_javob2 += 1
            else:
                print(f"Noto'g'ri! ❌ To'g'ri javob: {javob}")
        except ValueError:
            print("Iltimos harflar yoki onlik son ko'rinishida javob yozmang\nJavobingiz hisobga olinmaydi")
        
        number += 1  
    
    print(f"\nDastur yakunlandi! 10 ta misoldan {togri_javob2} ta yechdingiz.")
    print(f"Siz 20 ta savoldan {togri_javob+togri_javob2} ta yechdingiz. ")