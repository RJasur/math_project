import random
import math

print("Matematik misollar yechishga xush kelibsiz!")

# 1-bosqich
number = 0 
togri_javob = 0  

while number < 10:
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    amal = random.choice(['+', '-', '*', '/'])
    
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
            togri_javob += 1
        else:
            print(f"Noto'g'ri! ❌ To'g'ri javob: {javob}")
    except ValueError:
        print("Iltimos harflar yoki onlik son ko'rinishida javob yozmang\nJavobingiz hisobga olinmaydi")
    number += 1

print(f"\nDastur yakunlandi! 10 ta misoldan {togri_javob} ta yechdingiz.")

if togri_javob < 8:
    print("Siz keyingi bosqichga o'ta olmadingiz\nQayta harakat qilib ko'ring")
else:
    print("Tabriklayman siz 2-bosqichga o'tdingiz")
    
    # 2-bosqich
    number = 0
    togri_javob2 = 0
    
    while number < 10:
        amal = random.choice(['+', '-', '*', '/', '√'])
        
        if amal == '√':
            c = random.randint(1, 15) ** 2  # Tuzatildi: ** operatori qo'shildi
            javob = int(math.sqrt(c))
            print(f"\nSavol {number+1}: √{c} = ?")
        else:
            c = random.randint(20, 70)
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

    if togri_javob2 < 7:
        print("Siz keyingi bosqichga o'ta olmadingiz\nQayta urinib ko'ring")
    else:
        print("Tabriklaymiz siz 3-bosqichga o'tdingiz")
        
        # 3-bosqich
        number = 0
        togri_javob3 = 0

        while number < 10:
            amal = random.choice(['+', '-', '*', '/'])
            e = random.randint(1, 10)
            f = random.randint(1, 10)
            original_e, original_f = e, f

            operator_e = random.choice(['', '√', '²', '³'])
            operator_f = random.choice(['', '√', '²', '³'])

            # Operatorlarni qo'llash
            if operator_e == '√':
                e = round(math.sqrt(e), 2)
            elif operator_e == '²':
                e = e ** 2
            elif operator_e == '³':
                e = e ** 3

            if operator_f == '√':
                f = round(math.sqrt(f), 2)
            elif operator_f == '²':
                f = f ** 2
            elif operator_f == '³':
                f = f ** 3

            # Bo'lish uchun sonni tekshirish
            if amal == '/':
                while f == 0:  # Nolga bo'lishdan qochish
                    f = random.randint(1, 10)
                    original_f = f
                    if operator_f == '√':
                        f = round(math.sqrt(f), 2)
                    elif operator_f == '²':
                        f = f ** 2
                    elif operator_f == '³':
                        f = f ** 3

            # Hisoblash
            if amal == '+':
                javob = e + f
            elif amal == '-':
                javob = e - f
            elif amal == '*':
                javob = e * f
            else:
                javob = round(e / f, 2)

            # Savolni ko'rsatish
            savol_e = f"√{original_e}" if operator_e == '√' else f"{original_e}{operator_e}"
            savol_f = f"√{original_f}" if operator_f == '√' else f"{original_f}{operator_f}"
            print(f"\nSavol {number+1}: {savol_e} {amal} {savol_f} = ?")

            try:
                f_javob = float(input("Javobingiz: "))
                if round(f_javob, 2) == round(javob, 2):
                    print("To'g'ri! ✅")
                    togri_javob3 += 1
                else:
                    print(f"Noto'g'ri! ❌ To'g'ri javob: {javob}")
            except ValueError:
                print("Noto'g'ri format! Faqat son kiriting.")

            number += 1

        print(f"\nDastur yakunlandi! 10 ta misoldan {togri_javob3} ta yechdingiz.")

       print(" Siz 30 ta misoldan umumiy {togri_javob+togri_javob2+togri_javob3}ta yechdingiz ")