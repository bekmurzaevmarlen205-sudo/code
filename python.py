# тапшырма 1
# num = int(input("Санды жазыныз: "))
# if num > 0:
#    print("Сиздин сан оң сан.")
# elif num < 0:
#    print("Сиздин сан терс сан.")
# else:
#    print("Сиздин сан нөлгө барабар.")







# тапшырма 2
# num = int(input("Санды жазыныз: "))
# if num % 2 == 0:
#    print("Сиздин сан жуп сан.")
# else:
#    print("Сиздин сан так сан.")






# тапшырма 4
# num = int(input("Санды жазыныз: "))
# num1 = int(input("Экинчи санды жазыныз: "))
# if num > num1:
#    print("Биринчиси экинчисинен чон.")
# elif num < num1:
#    print("Экинчиси биринчисинен чон.")
# else:
#    print("Эки сан барабар.")




# тапшырма 5
# num = int(input("Балл киргизиниз: "))
# if num >= 90:
#    print("Сиздин бааңыз: 5")
# elif num >= 80:
#    print("Сиздин бааңыз: 4")
# elif num >= 70:
#    print("Сиздин бааңыз: 3")
# else:
#    print("Сиздин бааңыз: 2")




# тапшырма 6
# password = input("Сиздин паролду жазыныз: ")
# if password == "1122":
#    print("Кош келдиниз.")
# else:
#    print("Сиздин парол туура эмес.")





# тапшырма 7
# a = int(input("Биринчисин жазыныз: "))
# b = int(input("Экинчисин жазыныз: "))
# c = int(input("Үчүнчүсүн жазыныз: "))
# if a > b and a > c:
#     print("Биринчиси экинчисинен жана үчүнчүсүнөн чон.")
# elif b > a and b > c:
#     print("Экинчиси биринчисинен жана үчүнчүсүнөн чон.")
# else:
#     print("Үчүнчүсү биринчисинен жана экинчисинен чон.")





# тапшырма 8
# colkulator = input("Калькуляторду тандаңыз (+, -, *, /): ")
# num1 = float(input("Биринчисин жазыныз: "))
# num2 = float(input("Экинчисин жазыныз: "))
# if colkulator == "+":
#    print("Жооп:", num1 + num2)
# elif colkulator == "-":
#    print("Жооп:", num1 - num2)
# elif colkulator == "*":
#    print("Жооп:", num1 * num2)
# elif colkulator == "/":
#    if num2 != 0:
#       print("Жооп:", num1 / num2)
#    else:
#       print("Нөлгө бөлүү мүмкүн эмес.")





# тапшырма 9
# age = int(input("Жашыңызды жазыныз: "))
# if age <= 6:
#    print("билет акысыз")
# elif age <= 18:
#    print("билет 200 сом")
# elif age <= 60:
#    print("билет 250 сом")
# else:
#    print("билет 100 сом")




# тапшырма 10
# a = float(input("Биринчисин жазыныз: "))
# b = float(input("Экинчисин жазыныз: "))
# c = float(input("Үчүнчүсүн жазыныз: "))
# if a + b > c and a + c > b and b + c > a:
#    print("Бул үч бурчтук түзүлөт.")
# else:
#    print("Бул үч бурчтук түзүлбөйт.")




# тапшырма 11
# password = input("Сиздин паролду жазыныз: ")
# password1 = input("Логин киргизиниз: ")
# if password == "1122" and password1 == "somi":
#    print("Кош келдиниз.")
# else:
#    print("Сиздин парол же логин туура эмес.")




# тапшырма 13
# a = float(input("Биринчи санды киргизиңиз: "))
# b = float(input("Экинчи санды киргизиңиз: "))
# c = float(input("Үчүнчү санды киргизиңиз: "))

# ort = (a + b + c) / 3

# print("Орточо арифметикалык мааниси:", ort)

# if ort > 80:
#    print("Жогорку көрсөткүч")
# elif ort >= 50:
#    print("Орточо көрсөткүч")
# else:
#    print("Төмөн көрсөткүч")





# тапшырма 14
# balance = 10000

# money = float(input("Канча акча алгыңыз келет? "))

# if money <= 0:
#    print("Ката! Сумма 0дөн чоң болушу керек.")
# elif money > balance:
#    print("Ката! Эсепте мынча акча жок.")
# else:
#    balance = balance - money
#    print("Акча ийгиликтүү алынды!")
#    print("Калган акча:", balance, "сом")




# тапшырма 15
# let = input("Тандоо киргизиниз (Таш, Кагаз, Кайчы): ")
# let1 = input("Экинчи оюнчу тандоо киргизиниз (Таш, Кагаз, Кайчы): ")
# if let == let1:
#    print("Оюн тең чыкты!")
# elif (let == "Таш" and let1 == "Кайчы") or (let == "Кагаз" and let1 == "Таш") or (let == "Кайчы" and let1 == "Кагаз"):
#    print("Биринчи оюнчу утту!")
# elif (let1 == "Таш" and let == "Кайчы") or (let1 == "Кагаз" and let == "Таш") or (let1 == "Кайчы" and let == "Кагаз"):
#    print("Экинчи оюнчу утту!")
# else:
#    print("Ката! Тандоо туура эмес.")





# тапшырма 15
# let = input("Тандоо киргизиниз (Таш, Кагаз, Кайчы): ")
# let1 = input("Экинчи оюнчу тандоо киргизиниз (Таш, Кагаз, Кайчы): ")
# if let == let1:
#    print("Оюн тең чыкты!")
# elif (let == "Таш" and let1 == "Кайчы") or (let == "Кагаз" and let1 == "Таш") or (let == "Кайчы" and let1 == "Кагаз"):
#    print("Биринчи оюнчу утту!")
# elif (let1 == "Таш" and let == "Кайчы") or (let1 == "Кагаз" and let == "Таш") or (let1 == "Кайчы" and let == "Кагаз"):
#    print("Экинчи оюнчу утту!")
# else:
#    print("Ката! Тандоо туура эмес.")




# тапшырма 16
# num1 = (5)
# num = int(input("Санды жазыныз: "))
# if num > num1:
#    print("Сиздин сан чон.")
# elif num < num1:
#    print("Сиздин сан кичине.")
# else:
#    print("Сиздин сан барабар.")






# тапшырма 18
# temp = float(input("Температураны жазыныз: "))
# if temp >= 30:
#    print("Кун ыссык")
# elif temp >= 20:
#    print("Кун жылуу")
# elif temp >= 10:
#    print("Нормалдуу кун")
# elif temp >= 0:
#    print("Кун суук")
# else:
#    print("Кун абдан суук")




# a = 0
# while a <= 19:
#     a += 1
#     print(a,"-жууп саан: ")
#     print(a+1,"+так саан: ")
#     a += 2




# age = "18"
# kiritilgen = "" 

# while kiritilgen !=age:
#     kiritilgen = input("Жашынызды киргизиниз")
#     if kiritilgen !=age:
#         print("Ката кайра аракет кылып корунуз") 




    
    
    

# a = 1 
# r = 1

# while r <= 10:
#     a = a * r
#     r = r+1
    
#     print(a)







# r1 = 0
# n2 = 0
# w3 = int(input("товардын баасын киргиз:"))
# while w3 != -1:
#     r1 = r1 + w3
#     n2 += 1
#     w3 = int(input("дагы: "))
# print("жалпы сумма:", r1)
# print("канча товардын баасын жаздыныз:", n2)






# t1 = "1234"
# r2 = 0

# while r2 < 3:
#     w3 = input("PIN-кодду киргизиңиз: ")
#     r2 += 1

#     if w3 == t1:
#         print("Кабинетке кош келдиңиз!")
#     else:
#         print("PIN-код туура эмес!")

# if r2 == 3 and w3 != t1:
#     print("Картаңыз блок болуп калды!")





# m1 = ("мара","мари","марик")
# for n2 in m1:
#     print(n2)






# for i in range (1,20):
#     print(i)





# summa=0
# for i in range (1,6):
#     summa+=i
#     print("сумма:",summa)






# san = int(input("санды киргизиниз"))
# for i in range(1,11):
#     print(san, "x", i, "=", san *i)


    
    
    
# t2 = input("кимди куттуктайбыз? ")
# n1 = int(input("канча жолу кайталайсын? "))
# for i in range(1, n1 + 1 ):
#     print(f"{i}. Туулган кунун менен, {t2}!")



    
    
    
# names = ["iskhak","aibek","nurlan","aizada"]
# names.append("aibek")
# print(names)





# nams = ["iskhak","aibek","nurlan","aizada"]
# nams.append("aibek")
# for name in nams:
#     print (name)





# b1 = ["алма","банан","чие"]
# b1.insert(1,"апельсин")
# print(b1)






# b1 = ["алма","банан","чие"]
# b1.remove("банан")
# print(b1)





# fruits = ["алма","банан","чие"]
# fruits.remove("банан")
# print(fruits)





# fruits = ["алма","банан","чие"]
# fruits.pop(1)
# print(fruits)





# numbers = [4, 2, 8, 7, 3]
# numbers.sort()
# print(numbers)




# numbers = [4, 2, 8, 7, 3]
# numbers.remove(7)
# print(numbers)



# numbers = [4, 2, 8, 7, 3,5,4,2,4]
# numbers.reverse()
# print(numbers)





# b1 = ["алма","банан","чие"]
# print(len(b1))




# n2 = [4, 2, 8, 7, 3,4,2,3,2]
# print(n2.count(2))




# m1 = []

# for i in range(3):
#     name = input (f"{i+1}-атынызды жазыныз:")
#     m1.append(name)
# print("сиздин тизмениз:", m1)






# numbers = [1,2,3,4,5,6,7,8,9,10]

# even = []

# for i in numbers:
#     if i % 2 == 0:
#         even.append(i)
# print("Жуп сандар:", even)





# m1 = ["улар","нуркыз","айдеми","нуртилек","хангелди"]
# m1.append("самаган")
# m1.append("мара")
# m1.append("алина")
# m1.remove("хангелди")
# m1.remove("нуртилек")
# for name in m1:
#     print (name)
# print(m1)

 



# count = 0

# for i in range(1,51):

#     if i % 3 and i % 5 == 0:
#         print(i, "-3ко жана 5ке болунот")
#         count += 1

#     elif i % 3 == 0:
#         print(i,"- 3ко болунот")
#         count += 1

#     elif i % 5 == 0:
#         print(i, "- 5ке болунот")
#         count += 1

#     else:
#         print(i, "- болунбойт")

#     print("жалпы саны:", count)





# total = 0
# count = 0

# for i in range(1,21):
    
#     if i % 2==0:
#         print(i)
#         total += 1
        
#     else:
#         count += 1
        
# print("жуп сандардын суммасы:", total)
# print("так сандардын саны:", count)





# balance = 10000
# money = int(input("Канча акча алгыңыз келет? "))

# if money <= 0:
#     print("Туура эмес сумма")

# elif money > balance:
#     print("Акча жетишсиз")

# elif money % 100 != 0:
#     print("100 сомдук бирдик менен гана алууга болот")

# else:
#     balance = balance - money
#     print("Акча берилди:", money, "сом")
#     print("Эсепте калган акча:", balance, "сом")






# kilometr = float(input("Канча километр жүрдүңүз? "))

# if kilometr < 0:
#     print("Туура эмес аралык")
# else:
#     jalpy_baa = 100 + (kilometr * 25)
#     print(f"Жалпы баа: {jalpy_baa} сом")
    
#     if jalpy_baa > 500:
#         print("Кымбат жол")
#     else:
#         print("Жеткиликтүү баа")





# total = 0

# for i in range (1, 6):
#     price = float(input("товардын баасын киргизиниз:"))
#     total += price
#     if price >= 1000:
#          print("кымбат товар")
#     else:
#          print("жеткиликтуу товар")

# print("бардык товарлардын жалпы баасы:", total, "сом")







# kireshe = 0
# total = 0
# for i in range(1, 8):
#     print(i, '- кардар')
#     baasy = int(input("Товардын баасын киргиз:"))
#     if baasy >= 500:
#         sk = baasy * 0.10
#         jalpy_baa = baasy - sk
#         print("10 пайыз арзандатуу бар")
#         print(f"Арзандатылган жалпы сумма {jalpy_baa}")
    # else:
    #     jalpy_baa = baasy
    # print(f'Акыркы толом {jalpy_baa} сом')  
    # kireshe += jalpy_baa    
    # print(f'Жалпы киреше {kireshe}')  
#     if jalpy_baa > total:
#         total = jalpy_baa 
# print(f'Эн коп тологон кардар{total}')





# n1 = int(input("билеттин баасын"))
# if n1 < 7:
#     print("сизге билет акысыз")
# elif n1 < 17:
#     print("сизге билеттин баасы 200 сом")
# elif n1 < 60:
#     print("сизге билеттин баасы 250 сом")
# else:
#     print("сизге билеттин баасы 100 сом")




# temperature = int(input("абарайы"))
# if temperature < 5:
#     print("абарайы суук")
# elif temperature < 15:
#     print("абарайы нормалдуу")
# else:
#     print("абарайы жылуу")





# for i in range(5):
#     print("i:сырткы цикл")
#     for j in range(5):
#         print("j:ички цикл")



# total = 0
# kireshe = 0
# km10 = 0

# for i in range(1, 9):
#     print(i, '- кардар')

#     km  = int(input("канча киломерт жүрдүңүз? "))

#     if km < 0:
#         print("Туура эмес аралык")

#     elif km == 0:
#         print("Жалпы баа: 150 сом") 

#     else:
#         jalpy_baa = 150 + (km - 3) * 40
#         print(f"Жалпы баа: {jalpy_baa} сом")
#     if km > 10:
#          kireshe += jalpy_baa
#          print(f'Жалпы киреше {kireshe} сом')

#          if jalpy_baa > total:
#              total = jalpy_baa

#              print(f'Эн коп тологон кардар{total}')
#          if km >= 10:
#              km10 += 1


# print("----------------------")
# print(f'Жалпы киреше: {kireshe}')
# print(f'Эң көп төлөм: {total}') 
# print(f'10 кмден ашык жүргөн кардарлардын саны: {km10}')





# total = 0
# max_price = 0
# count = 0

# for i in range(1, 9):
#     print(i, "- кардар")

#     km = float(input("Канча км жүрдүңүз? "))

#     if km <= 0:
#         print("Туура эмес аралык")
#         price = 0

#     elif km <= 3:
#         price = 150

#     else:
#         price = 150 + (km - 3) * 40

#     if km > 10:
#         price = price + price * 0.15
#         count += 1

#     print("Төлөм:", price, "сом")

#     total += price

#     if price > max_price:
#         max_price = price

# print("----------------------")
# print("Жалпы киреше:", total)
# print("Эң көп төлөм:", max_price)
# print("10 кмден көп жүргөндөр:", count)







# ters = 0 
# on = 0
# nol = 0 

# for i in range(1,11):
#     print(i, 'сан')
#     sany = int(input('сан жаз: '))
#     if sany < 0:
#         print(sany, '- терс сан')
#         ters +=1
#     elif sany > 0:
#         print(sany, '- он сан')
#         on += 1
#     else:
#         print(sany, '- нолго барабар ')
#         nol +=1

# print('терс сан' ,ters)
# print('он сан ',on)
# print('нолго барабар',nol)






# def calculate_age(birth_year):
#     return 2026 - birth_year

# print(calculate_age(1988))







# def calculate_price(price, quantity):
#     return price * quantity

# print(calculate_price(200, 10))

# def calculate_area(length, width):
#     return length * width

# print(calculate_area(5, 10))







# def calculate_price(m1,n2):
#     total = m1 * n2
#     if total > 5000:
#         total *= 0.90
#         print("скидка 10%",total)
#     return total

# m1 = int(input("товардын баасы: "))
# n2 = int(input("товардын саны: "))

# total = calculate_price(m1, n2)
# print("жалпы сумма: ",total)









# def square(n1):
#     return n1 * n1

# result = square(15)
# print(result)



# name = "марлен"
# name = input("атынызды жазыныз: ")
# lower_name = name.lower()
# print(lower_name)





# name = input("атынызды жазыныз: ")
# length = len(name)
# print("атыныздын узундугу:", length)




# name = input("атынызды жазыныз: ")
# name = name.strip()
# print(name)



# name = "марлен"
# name = input("атынызды жазыныз: ")
# upper_name = name.upper()
# print(upper_name)





# m1 = input("сиз эмнеге кызыгасыз: ")
# text = "Сиз кызыккан спорт: " + m1
# n2_text = text.replace("кызыгасыз", "кызыксыз")
# print(n2_text)






# n2 = ("дуйшомбу", "шейшемби", "шаршемби", "бейшемби", "жума", "ишемби", "жекшемби")
# print(n2[0], n2[6])






# w1 = {1,2,3,4,5,5,6}
# print(w1) 








# student_1 = {1,2,3,4,5}
# student_2 = {4,5,6,7,}
# print(len(student_1), len(student_2)) 








# e1 = [1,2,3,4,5]
# b2 = [5,6,7,8,9,]
# print(e1 + b2)
# print(set(e1).intersection(set(b2)))









# student_1 = {
#     "name": "марлен",
#     "age": 16,
#     "grade": 2,
# }
# print(student_1["name"], student_1["age"], student_1["grade"])





# student_1 = {
#     "name": "марлен",
#     "age": 16,
#     "grade": 2,
#     "city": "кызыл-кия",
# }
# print(student_1["name"], student_1["age"], student_1["grade"], student_1["city"])






# student_1 = {
#     "name": "марлен",
#     "age": 17,
#     "grade": 2,
#     "city": "кызыл-кия"
# }
# print(student_1["name"], student_1["age"], student_1["grade"], student_1["city"])








# n1 = int(input("жашынызды жазыныз"))
# m2 = input("студетсизби?(ооба/жоок):")
# b3 = int(input("канча билет аласыз"))
# if n1 <= 0 or b3 <= 0:
#     print("тура эмес жаш же тура эмес сан!")
# else:
#     if n1 < 12:
#         baa = 100
#         print("билеттин баасы 100 сом")
#     elif n1 <= 17:
#         baa = 150
#         print("билеттин баасы 150 сом")
#     elif n1 < 18:
#         baa = 200
#         print("билеттин баасы 200 сом")
# jalpy_baa =+ baa 
# print (jalpy_baa)







# PIN_KOD = "1234"
# MAKS_ARAKET = 3
# balans = 20000.0


# def summa_sooru(tekst):
#     """Колдонуучудан оң сумма сурайт. Туура эмес болсо None кайтарат."""
#     kirgizilgen = input(tekst).strip()
#     try:
#         summa = float(kirgizilgen.replace(",", "."))
#     except ValueError:
#         print("Ката: сан киргизиңиз!")
#         return None
#     if summa <= 0:
#         print("Ката: сумма нөлдөн чоң болушу керек (терс сумма уруксат эмес)!")
#         return None
#     return summa


# def pin_tekshiruu():
#     for araket in range(1, MAKS_ARAKET + 1):
#         pin = input("PIN-кодду киргизиңиз: ").strip()
#         if pin == PIN_KOD:
#             print("PIN-код туура. Кош келиңиз!\n")
#             return True
#         kalgan = MAKS_ARAKET - araket
#         if kalgan > 0:
#             print(f"PIN-код туура эмес. Дагы {kalgan} аракет калды.")
#     print("3 жолу туура эмес киргизилди. Карта бөгөттөлдү!")
#     return False


# def menyu():
#     print("\n===== БАНКОМАТ =====")
#     print("1. Балансты текшерүү")
#     print("2. Акча алуу")
#     print("3. Акча салуу")
#     print("4. Чыгуу")


# def balans_korsotuu():
#     print(f"Сиздин балансыңыз: {balans:,.2f} сом")


# def akcha_aluu():
#     global balans
#     summa = summa_sooru("Алынуучу сумманы киргизиңиз: ")
#     if summa is None:
#         return
#     if summa > balans:
#         print(f"Балансыңызда акча жетишсиз! Баланс: {balans:,.2f} сом")
#         return
#     balans -= summa
#     print(f"{summa:,.2f} сом алынды. Калган баланс: {balans:,.2f} сом")


# def akcha_saluu():
#     global balans
#     summa = summa_sooru("Салынуучу сумманы киргизиңиз: ")
#     if summa is None:
#         return
#     balans += summa
#     print(f"{summa:,.2f} сом салынды. Жаңы баланс: {balans:,.2f} сом")


# def main():
#     if not pin_tekshiruu():
#         return
#     while True:
#         menyu()
#         tandoo = input("Тандоо (1-4): ").strip()
#         if tandoo == "1":
#             balans_korsotuu()
#         elif tandoo == "2":
#             akcha_aluu()
#         elif tandoo == "3":
#             akcha_saluu()
#         elif tandoo == "4":
#             print("Рахмат! Саламат болуңуз.")
#             break
#         else:
#             print("Ката: 1ден 4кө чейин тандаңыз!")


# if __name__ == "__main__":
#     main()








# STUDENT_ARZANDATUU = 0.20   # студенттерге 20%
# KOP_BILET_ARZANDATUU = 0.10  # 5+ билетке кошумча 10%
# KOP_BILET_SAN = 5


# def bilet_bahasy(jash):
#     if jash < 12:
#         return 100
#     if jash < 18:
#         return 150
#     return 250


# def san_suro(soz, min_mani, max_mani):
#     """Бүтүн сан сурайт. Туура эмес болсо ката чыгарат (ValueError)."""
#     текст = input(soz).strip()
#     try:
#         мани = int(текст)
#     except ValueError:
#         raise ValueError("Бүтүн сан киргизиңиз.")
#     if мани < min_mani or мани > max_mani:
#         raise ValueError(f"Маани {min_mani} менен {max_mani} аралыгында болушу керек.")
#     return мани


# def студентби_суро():
#     жооп = input("Студентсизби? (ооба/жок): ").strip().lower()
#     if жооп in ("ооба", "о", "да", "yes", "y"):
#         return True
#     if жооп in ("жок", "ж", "нет", "no", "n"):
#         return False
#     raise ValueError("'ооба' же 'жок' деп жооп бериңиз.")


# def main():
#     print("===== КИНОТЕАТР =====")
#     try:
#         jash = san_suro("Жашыңыз: ", 1, 120)
#         student = студентби_суро()
#         san = san_suro("Канча билет аласыз: ", 1, 100)
#     except ValueError as ката:
#         print(f"Ката: {ката}")
#         return

#     баасы = bilet_bahasy(jash)
#     жалпы = баасы * san
#     print(f"\nБир билеттин баасы: {баасы} сом")
#     print(f"Билет саны: {san}")
#     print(f"Баштапкы сумма: {жалпы:.2f} сом")

#     if student:
#         жалпы *= 1 - STUDENT_ARZANDATUU
#         print("Студенттик арзандатуу (20%) колдонулду")

#     if san >= KOP_BILET_SAN:
#         жалпы *= 1 - KOP_BILET_ARZANDATUU
#         print("Көп билет үчүн арзандатуу (10%) колдонулду")

#     print(f"\nТөлөнө турган сумма: {жалпы:.2f} сом")


# if __name__ == "__main__":
#     main()









# # 1. Окуучунун маалыматтарын алуу
# name = input("Окуучунун аты-жөнүн киргизиңиз: ")
# age = int(input("Окуучунун жашын киргизиңиз: "))
# score = int(input("Окуучунун алган баллын киргизиңиз: "))


# # 2. Маалыматты файлга жазуу
# with open("student.txt", "w", encoding="utf-8") as file:
#     file.write(f"Аты-жену: {name}\n")
#     file.write(f"Жашы: {age}\n")
#     file.write(f"Алган баллы: {score}\n")
# print ("\nМаалымат файлга ийгиликтуу сакталды!")


# # 3. Файлды кайра ачып, маалыматты окуу
# with open("student.txt", "r", encoding="utf-8") as file:
#     content = file. read ()


# # 4. Экранга чыгаруу
# print("\n --- ОКУУЧУНУН МААЛЫМАТТАРЫ--. ")
# print(content)








# # -*- coding: utf-8 -*-
# # Мектептин ашканасы - заказ кабыл алуу программасы

# MENU = {
#     1: ("Плов", 150),
#     2: ("Лагман", 180),
#     3: ("Самса", 60),
#     4: ("Чай", 30),
#     5: ("Сок", 50),
# }

# START_BALANCE = 2000      # кардардын акчасы (сом)
# DISCOUNT_LIMIT = 500      # ушул сумманын үстүндө арзандатуу
# DISCOUNT_PERCENT = 5      # арзандатуу пайызы


# def show_menu():
#     print("\n===== МЕНЮ =====")
#     for num, (name, price) in MENU.items():
#         print(f"{num}. {name:<8} {price} сом")
#     print("0. Заказды аяктоо жана чек алуу")
#     print("================")


# def read_int(prompt):
#     """Бүтүн сан окуйт, сан эмес болсо None кайтарат."""
#     try:
#         return int(input(prompt).strip())
#     except ValueError:
#         return None


# def print_receipt(orders, balance):
#     print("\n" + "=" * 44)
#     print("            АКЫРКЫ ЧЕК")
#     print("=" * 44)
#     if not orders:
#         print("Заказ жок.")
#     else:
#         total_sum = 0
#         total_discount = 0
#         for i, o in enumerate(orders, 1):
#             print(f"{i}. {o['name']} x{o['qty']} "
#                   f"({o['price']} сом)  = {o['subtotal']:.2f} сом")
#             if o["discount"] > 0:
#                 print(f"   Арзандатуу {DISCOUNT_PERCENT}%: -{o['discount']:.2f} сом")
#             print(f"   Төлөнчү сумма: {o['total']:.2f} сом")
#             total_sum += o["total"]
#             total_discount += o["discount"]
#         print("-" * 44)
#         print(f"Жалпы арзандатуу : {total_discount:.2f} сом")
#         print(f"ЖАЛПЫ СУММА      : {total_sum:.2f} сом")
#     print(f"Калган акча      : {balance:.2f} сом")
#     print("=" * 44)
#     print("Рахмат! Жакшы табит!")


# def main():
#     balance = float(START_BALANCE)
#     orders = []  # кабыл алынган заказдардын тизмеси

#     print("Мектептин ашканасына кош келиңиз!")
#     print(f"Сиздин акчаңыз: {balance:.0f} сом")

#     while True:
#         show_menu()
#         choice = read_int("Тамакты тандаңыз (номери): ")

#         if choice is None or (choice != 0 and choice not in MENU):
#             print("КАТА: мындай тамак менюда жок! Кайра тандаңыз.")
#             continue

#         if choice == 0:
#             break

#         name, price = MENU[choice]

#         qty = read_int(f"'{name}' канча даана? ")
#         if qty is None or qty <= 0:
#             print("КАТА: санды туура киргизиңиз (1, 2, 3 ...).")
#             continue

#         subtotal = price * qty
#         discount = 0.0
#         if subtotal > DISCOUNT_LIMIT:
#             discount = subtotal * DISCOUNT_PERCENT / 100
#         total = subtotal - discount

#         if total > balance:
#             print(f"Акчаңыз жетпейт! Заказ кабыл алынган жок. "
#                   f"Керек: {total:.2f} сом, бар: {balance:.2f} сом.")
#             continue

#         balance -= total
#         orders.append({
#             "name": name, "price": price, "qty": qty,
#             "subtotal": subtotal, "discount": discount, "total": total,
#         })

#         print(f"Заказ кабыл алынды: {name} x{qty} = {total:.2f} сом"
#               + (f" (арзандатуу {DISCOUNT_PERCENT}% менен)" if discount else ""))
#         print(f"Калган акча: {balance:.2f} сом")

#     print_receipt(orders, balance)


# if __name__ == "__main__":
#     main()









# # -*- coding: utf-8 -*-
# # Студенттин орточо баллын эсептөө программасы

# SUBJECT_COUNT = 3


# def read_score(number):
#     """0-100 аралыгындагы баллды окуйт, туура эмес болсо кайра сурайт."""
#     while True:
#         text = input(f"{number}-предметтен балл (0-100): ").strip().replace(",", ".")
#         try:
#             score = float(text)
#         except ValueError:
#             print("КАТА: сан киргизиңиз!")
#             continue
#         if 0 <= score <= 100:
#             return score
#         print("КАТА: балл 0 менен 100дүн аралыгында болушу керек!")


# def get_grade(avg):
#     if avg > 80:
#         return "Мыкты"
#     elif avg > 60:
#         return "Жакшы"
#     elif avg > 40:
#         return "Канааттандырарлык"
#     else:
#         return "Экзаменден өтпөдү"


# def main():
#     while True:
#         name = input("Студенттин аты-жөнү: ").strip()
#         if name:
#             break
#         print("КАТА: аты-жөнүн киргизиңиз!")

#     scores = [read_score(i) for i in range(1, SUBJECT_COUNT + 1)]
#     average = sum(scores) / SUBJECT_COUNT

#     print("\n" + "=" * 36)
#     print(f"Студент        : {name}")
#     for i, s in enumerate(scores, 1):
#         print(f"{i}-предмет      : {s:g}")
#     print(f"Орточо балл    : {average:.2f}")
#     print(f"Жыйынтык       : {get_grade(average)}")
#     print("=" * 36)


# if __name__ == "__main__":
#     main()












# prices = [500, 1200, 300, 2500, 800, 400]

# EXPENSIVE_LIMIT = 1000    
# CHEAP_LIMIT = 500        
# DISCOUNT_LIMIT = 5000    
# DISCOUNT_PERCENT = 10

# # 1. Бардык товарлардын суммасы
# total = sum(prices)
# print(f"Бардык товарлардын суммасы: {total} сом")

# # 2. 1000 сомдон кымбат товарлар
# expensive = [p for p in prices if p > EXPENSIVE_LIMIT]
# print(f"{EXPENSIVE_LIMIT} сомдон кымбат товарлар: {expensive}")

# # 3. 500 сомдон арзан товарлардын саны
# cheap_count = len([p for p in prices if p < CHEAP_LIMIT])
# print(f"{CHEAP_LIMIT} сомдон арзан товарлардын саны: {cheap_count}")

# # 4. 5000 сомдон жогору болсо 10% арзандатуу
# if total > DISCOUNT_LIMIT:
#     discount = total * DISCOUNT_PERCENT / 100
#     final_total = total - discount
#     print(f"Жалпы сумма {DISCOUNT_LIMIT} сомдон жогору, {DISCOUNT_PERCENT}% арзандатуу берилди.")
#     print(f"Арзандатуу: {discount:.2f} сом")
#     print(f"Төлөнчү сумма: {final_total:.2f} сом")
# else:
#     print("Арзандатуу жок.")
#     print(f"Төлөнчү сумма: {total} сом")










# # -*- coding: utf-8 -*-
# # Банкомат (ATM) программасы

# CORRECT_PIN = "4321"
# MAX_PIN_ATTEMPTS = 3
# DAILY_LIMIT = 10000      
# MIN_WITHDRAW = 100      
# WITHDRAW_STEP = 100       


# def check_pin():
#     """PIN-кодду 3 жолуга чейин сурайт. Туура болсо True, болбосо False."""
#     for attempt in range(1, MAX_PIN_ATTEMPTS + 1):
#         pin = input("PIN-кодду киргизиңиз: ").strip()
#         if pin == CORRECT_PIN:
#             print("PIN-код туура. Кош келиңиз!")
#             return True
#         left = MAX_PIN_ATTEMPTS - attempt
#         if left > 0:
#             print(f"PIN-код туура эмес! Калган аракет: {left}")
#     return False


# def read_amount(prompt):
#     """Сумманы окуйт, сан эмес болсо None кайтарат."""
#     try:
#         return int(input(prompt).strip())
#     except ValueError:
#         print("КАТА: сумманы бүтүн сан менен киргизиңиз!")
#         return None


# def show_menu():
#     print("\n===== БАНКОМАТ =====")
#     print("1. Балансты көрүү")
#     print("2. Акча алуу")
#     print("3. Акча салуу")
#     print("4. Акыркы операцияны көрүү")
#     print("5. Чыгуу")
#     print("====================")


# def main():
#     balance = 15000
#     withdrawn_today = 0     
#     last_operation = None   

#     if not check_pin():
#         print("PIN-код 3 жолу туура эмес киргизилди. Программа жабылды.")
#         return

#     while True:
#         show_menu()
#         choice = input("Тандоо (1-5): ").strip()

#         if choice == "1":
#             print(f"Сиздин балансыңыз: {balance} сом")

#         elif choice == "2":
#             amount = read_amount("Алуучу сумма: ")
#             if amount is None:
#                 continue
#             if amount < MIN_WITHDRAW:
#                 print(f"КАТА: минималдуу сумма {MIN_WITHDRAW} сом!")
#             elif amount % WITHDRAW_STEP != 0:
#                 print(f"КАТА: сумма {WITHDRAW_STEP}гө бөлүнүшү керек!")
#             elif withdrawn_today + amount > DAILY_LIMIT:
#                 available = DAILY_LIMIT - withdrawn_today
#                 print(f"КАТА: күндүк лимит {DAILY_LIMIT} сом. "
#                       f"Бүгүн дагы {available} сом ала аласыз.")
#             elif amount > balance:
#                 print("КАТА: балансыңызда акча жетишсиз! Операция аткарылган жок.")
#             else:
#                 balance -= amount
#                 withdrawn_today += amount
#                 last_operation = ("Акча алуу", amount, balance)
#                 print(f"{amount} сом алынды. Баланс: {balance} сом")

#         elif choice == "3":
#             amount = read_amount("Салуучу сумма: ")
#             if amount is None:
#                 continue
#             if amount <= 0:
#                 print("КАТА: сумма 0дөн чоң болушу керек!")
#             else:
#                 balance += amount
#                 last_operation = ("Акча салуу", amount, balance)
#                 print(f"{amount} сом салынды. Баланс: {balance} сом")

#         elif choice == "4":
#             if last_operation is None:
#                 print("Азырынча операция болгон жок.")
#             else:
#                 kind, amount, bal = last_operation
#                 print(f"Акыркы операция: {kind}, {amount} сом. "
#                       f"Ошондон кийинки баланс: {bal} сом")

#         elif choice == "5":
#             print("Рахмат! Жакшы калыңыз!")
#             break

#         else:
#             print("КАТА: 1ден 5ке чейинки санды тандаңыз!")


# if __name__ == "__main__":
#     main()









# file = open("student.txt", "r", encoding="utf-8")

# name1 = input("Атынызды жазыныз: ")
# name2 = input("Атынызды жазыныз: ")
# name3 = input("Атынызды жазыныз: ")

# with open("students.txt", "w", encoding="utf-8") as file:
#     file.write(f"Аты жону: {name1}\n")
#     file.write(f"Аты жону: {name2}\n")
#     file.write(f"Аты жону: {name3}\n")

# print("\nМаалымат файлга сакталды!✅")

# with open("students.txt", "r", encoding="utf-8") as file:
#     google = file.read()

# print("\n!!! Маалымат !!!")
# print(google)










# file = open("student.txt", "r", encoding="utf-8")

# name = input("Досум атынды жаз: ")
# tel = input("Досум телефон номеринди жаз: ")

# with open("students.txt", "w", encoding="utf-8") as file:
#     file.write(f"Аты: {name}\n")
#     file.write(f"Тел. номери: {tel}\n")

# print("\nМаалымат сакталды")

# with open("students.txt", "r", encoding="utf-8") as file:
#     pop = file.read()

# print("\n   Маалымат   ")
# print(pop)










# try:
#     number = int(input("сан киргизиниз:"))
#     print(number / 2)
# except ValueError:
#     print("санды туура киргиз!")







# try:
#     a = float(input("Биринчи сан: "))
#     b = float(input("Экинчи сан: "))
#     print("Жыйынтык:", a / b)
# except ValueError:
#     print("Ката: сан киргизиңиз, мисалы 5 же 2.5. Тамга же боштук болбосун.")
# except ZeroDivisionError:
#     print("Ката: нөлгө бөлүүгө болбойт.")







# from datetime import date

# def jash_esepte():
#     current_year = date.today().year
#     try:
#         birth_year = int(input("Туулган жылыңызды киргизиңиз: "))
#         if birth_year <= 0:
#             raise ValueError("Жыл оң сан болушу керек.")
#         if birth_year > current_year:
#             raise ValueError(f"Жыл {current_year}-жылдан чоң болбошу керек.")
#     except ValueError as e:
#         if "invalid literal" in str(e):
#             print("Ката: сан киргизиңиз (мисалы, 2010).")
#         else:
#             print(f"Ката: {e}")
#     else:
#         print(f"Сиздин жашыңыз: {current_year - birth_year}")

# jash_esepte()









# fruits = ["Алма", "Банан", "Апельсин", "Жүзүм", "Өрүк"]

# try:
#     index = int(input("Индекс киргизиңиз (0–4): "))
#     if index < 0:
#         raise IndexError
#     print(f"Мөмө: {fruits[index]}")
# except ValueError:
#     print("Ката: индекс сан болушу керек.")
# except IndexError:
#     print("Ката: мындай индекс жок. 0дон 4кө чейинки санды жазыңыз.")








# try:
#     count = int(input("Канча сабактын баасын киргизесиз? "))
#     if count < 0:
#         raise ValueError("Сабактардын саны терс болбошу керек.")

#     total = 0
#     for i in range(1, count + 1):
#         total += float(input(f"{i}-сабактын баасы: "))

#     average = total / count
#     print(f"Орточо баа: {average:.2f}")
# except ZeroDivisionError:
#     print("Ката: сабактардын саны 0 болууга тийиш эмес, нөлгө бөлүүгө болбойт.")
# except ValueError as e:
#     if "invalid literal" in str(e) or "could not convert" in str(e):
#         print("Ката: сан киргизиңиз.")
#     else:
#         print(f"Ката: {e}")












# prices = {"кофе": 120, "чай": 50, "самса": 70, "лагман": 220}

# name = input("Тамак же суусундуктун атын жазыңыз: ").strip().lower()

# try:
#     print(f"{name} баасы: {prices[name]} сом")
# except KeyError:
#     print("Мындай товар менюда жок")







# import random
# san = random.randint(1,10)
# print(san)




# import math
# import random

# print(math.sqrt(25))
# print(math.ceil(4.2))
# print(random.randint(1, 10))




# import math
# print(math.sqrt(15))





# import random

# kokustuk_san = random.randint(1, 100)
# print(f"1ден 100гө чейинки кокустук сан: {kokustuk_san}")

# import math

# san = float(input("Сан киргизиңиз: "))

# if san >= 0:
#     tamyr = math.sqrt(san)
#     print(f"{san} санынын квадраттык тамыры: {tamyr}")
# else:
#     print("Терс сандан чыныгы квадраттык тамыр чыкпайт!")


# import random

# # Компьютер 1ден 10го чейин бир сан тандайт
# qupuia_san = random.randint(1, 10)
# boljo = int(input("1ден 10го чейин бир сан тапкыла: "))

# if boljo == qupuia_san:
#     print("Азаматсың! Туура таптың!")
# else:
#     print(f"Таба албай калдың. Мен {qupuia_san} санын ойлогом.")







 
# n = int(input("сан жазыныз: "))
# print(f"кара{n}")
# for i in range(1,11):
#     print(f"{n} * {i} = {n * i }")









# import random 
# san = random.randint(1,6)
# print("сиздин саныныз: ",san)






# import random
# san = random.randint(100, 999)
# print("сиздин билеттин номери: ",san)






# import math
# san = math.ceil(7.3)
# san2 = math.floor(4.8)
# print("7.3 санын жогору жакка тегиздеди: ",san)
# print("4.8 санын ылдый жакка тегиздеди: ",san2)











# import random
# upai1 = 0 
# upai2 = 0
# for i in range(1,6):
#     print(i, "- оюн")
#     san1 = random.randint(1, 6)
#     san2 = random.randint(1, 6)
#     print("1-ойунчу саны: ", san1)
#     print("2-ойунчу саны: ", san2)

#     if san1 > san2:
#         upai1 += 1
#         print("1-ойунчу утту!")
#     elif san2 > san1:
#         upai2 += 1
#         print("2-ойунчу утту!")
#     else:
#         print("Тең ойнотушту!")
# print("жалпы упайлар: 1-ойунчу: ", upai1, " 2-ойунчу: ", upai2)
# if upai1 > upai2:
#     print("1-ойунчу утту!")
# else:
#     print("2-ойунчу утту!")
    
    
    
    
    
    
    
    
    

# import math

# N = int(input("Складдагы товарлардын саны (N): "))
# K = int(input("Бир кутуга батуучу товарлардын саны (K): "))

# if N < 0 or K <= 0:
#     print("Ката: N терс болбошу керек, K нөлдөн чоң болушу керек.")
# else:
#     boxes = math.ceil(N / K)
#     print(f"Керектүү кутулардын саны: {boxes}")









# import random

# n1 = 5
# m2 = 0
# for i in range(1, n1 + 1):
#     x = random.randint(1, 20)
#     u = random.randint(1, 20)
#     joop = int(input(f"{i}-суроо: {x} + {u} ="))
    
#     if joop == x + u:
#         print("туура жооп!")
#         m2 += 1
#     else:
#         print("туура эмес жооп!")







# import random

# kluch = "123456789987654321"
# uzundugu = int(input("Коддун узундугун жазыныз: "))
# kancha = int(input("Канча код керек: "))

# sanalgan = 0
# while sanalgan < kancha:
#     kod = ""
#     for i in range(uzundugu):
#         kod += random.choice(kluch)
#     print(kod)
#     sanalgan += 1









# import math
# san = int(input("канча санды эсептегиңиз келет: "))
# for i in range(1, san + 1):
#     r = float(input(f"{i}-санды жазыныз: "))
#     uzundugu = round(2 * math.pi * r, 2)
#     ayanty = round(math.pi * (r ** 2), 2)
    
#     print(f"{i}-сан: {r} радиустун узундугу: {uzundugu} жана аймагы: {ayanty}")








# import math 
# n = float(input("куптун четин киргиз (n): "))
# if n <= 0:
#     print("тура эмес кубтун четин он сан болушу керек!")
# else:
#     v = round(math.pow(n, 3), 2)
#     s = round(6 * math.pow(n, 2), 2)
#     print(f"колому (v): {v}\nтолук бетинин аянты (s): {s}")







# import random
# karta = ["туз", "кароль", "дама", "валет", "10", "9", "8", "7"]
# random.shuffle(karta)
# print(karta)









# import math 
# a = float(input("(сом): "))
# b = float(input("(%): "))
# t = float(input("(жыл): "))
# p = a * math.pow(1 + b / 100, t)
# print(f"Жыйынтык сумма: {a:.2f} сом")
# print(f"Пайда: {p - a:.2f} сом")








# import random
# upai1 = 0
# upai2 = 0
# while max(upai1, upai2) < 20:
#     san1 = random.randint(1, 6)
#     san2 = random.randint(1, 6)
#     print("1-ойунчу саны: ", san1)
#     print("2-ойунчу саны: ", san2)

#     if san1 > san2:
#         upai1 += 1
#         print("1-ойунчу утту!")
#     elif san2 > san1:
#         upai2 += 1
#         print("2-ойунчу утту!")
#     else:
#         print("Тең ойнотушту!")

#     print("жалпы упайлар: 1-ойунчу: ", upai1, " 2-ойунчу: ", upai2)
#     print("-----------------------------")

#     if upai1 >= 3:
#         print("1-ойунчу утту!")
#         break
#     elif upai2 >= 3:
#         print("2-ойунчу утту!")
#         break







# print("self.name: ", input("атынызды жазыныз: ))




# мисал 1

# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#     def show_info(self):
#         print("____________________________________")
#         print("--- Товар тууралуу маалымат ---")
#         print(f"товар: {self.name}, Баасы: {self.price} сом")
# product1 = Product("Алма", 100)
# product2 = Product("Банан", 150)

# product1.show_info()
# product2.show_info()







# мисал 2

# class Book:
#     def __init__(self, title, author, price,):
#         self.title = title
#         self.author = author
#         self.price = price

#     def show_info(self):
#         print("____________________________________")
#         print("--- Китеп тууралуу маалымат ---")
#         print(f"Китеп: {self.title}, Автор: {self.author}, Баасы: {self.price}")

# book1 = Book("1984", "Джордж Оруэлл", 300)
# book2 = Book("Гарри Поттер", "Джоан Роулинг", 400)

# book1.show_info()
# book2.show_info()







# мисал 3

# class Phone:
#     def __init__(self, model, brand, price):
#         self.model = model
#         self.brand = brand
#         self.price = price

#     def show_info(self):
#         print("____________________________________")
#         print("--- Телефон тууралуу маалымат ---")
#         print(f"Модель: {self.model}, Бренд: {self.brand}, Баасы: {self.price} сом")
# phone1 = Phone("Samsung Galaxy S26", "Samsung", 60000)
# phone2 = Phone("iPhone 16 pro", "Apple", 80000)

# phone1.show_info()
# phone2.show_info()







# мисал 4

# class Employee:
#     def __init__(self, name, position, salary):
#         self.name = name
#         self.position = position
#         self.salary = salary

#     def show_info(self):
#         print("____________________________________")
#         print("--- Қызметкер тууралуу маалымат ---")
#         print(f"Аты: {self.name}, кызматы: {self.position}, айлыгы: {self.salary} сом")
# Employee1 = Employee("Азамат", "Программист", 50000)
# Employee2 = Employee("Айжан", "Дизайнер", 45000)

# Employee1.show_info()
# Employee2.show_info()








# class ractangle:
#     def __init__(self, width, length):
#         self.width = width
#         self.length = length

#     def area(self):
#         return (self.width * self.length)

#     def perimeter(self):
#         return 2 * (self.width + self.length)
#         print(f"{self.width}, {self.length}")
# Ractangle1 = ractangle(10, 5)
# Ractangle2 = ractangle(20, 2)

# print(Ractangle1.area())
# print(Ractangle2.perimeter())








# class Student:
#     def __init__(self, name, age, math, python):
#         self.name = name
#         self.age = age
#         self.math = math
#         self.python = python

#     def show_info(self):
#         print(f"Аты: {self.name}, Жашы: {self.age}, Матем баа: {self.math}, Пайтон баасы: {self.python}")

#     def average(self):
#         return (self.math + self.python) / 2


# Student1 = Student("Марлен", 16, 5, 4)
# Student2 = Student("Нуртилек", 19, 5, 5)

# Student1.show_info()
# Student2.show_info()

# print(Student1.average())
# print(Student2.average())  










# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def show_info(self):
#         print(f"Аты: {self.name}, Жашы: {self.age} ")
        
# Student1 = Student("Marlen", 16)
# Student1.show_info()






# class phone:
#     def __init__(self, model):
#         self.module = model
#         self.is_on = False
#     def turn_on (self):
#         self.is_on = True
#         print(f"{self.module} күйгүзүлдү")
#     def turn_off (self):
#         print(f" {self.module} өчүрүлдү")
#     def show_status(self):
#         status = "күйүк" if self.is_on else "өчүк"
#         print(f"{self.module}, абалын: {status}")
        
# phone = phone("iphone")
# phone.turn_on()
# phone.show_status()
# phone.turn_off()
# phone.show_status()






# class ParkingLot:
#     def __init__(self, spots, fee, cars):
#         self.spots = spots    
#         self.fee = fee        
#         self.cars = cars      

#     def park_cars(self, incoming_cars, hours):
#         if incoming_cars <= 0 or hours <= 0:
#             print("Унаа саны же саат туура эмес!")
#             return

#         for i in range(1, incoming_cars + 1):
#             if self.spots > 0 and hours >= 1:
#                 self.spots -= 1
#                 self.cars += 1
#                 cost = hours * self.fee
#                 print(f"{i}-унаа киргизилди. Төлөм: {cost} сом")
#             else:
#                 print("Бош орун калган жок!")
#                 break

# lot = ParkingLot(spots=3, fee=50, cars=0)

# lot.park_cars(5, 2)
# print(f"Калган орун: {lot.spots}, ичиндеги унаалар: {lot.cars}")






# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def show_balance(self):
#         print(self.__balance)


# account = BankAccount(1200000)
# account.show_balance






# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def show_balance(self):
#         print("баланс:", self.__balance)

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount


# account = BankAccount(1000000)
# account.deposit(200000)
# account.show_balance()







# class user:
#     def __init__(self, name, age):
#         self.__name = name 
#         self.__age = age
        
#     def age(self):
#         return self.__age
    
#     def age(self, vline):
#         if vline >= 0:
#             self.__age = vline
#         else:
#             print("жаш терс болушу керек!")
            
#     def show_info(self):
#         print(f"атыныз {self.__name}, жашыныз: {self.__age}")
        
# account = user("Marlen", 15)
# account.show_info()

# account.age = 16
# print(account.age)





# class Tovar:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
        
#     def price(self):
#         return self.price
        
#     def price(self, vline):
#         if vline >= 0:
#             self.price = vline
#         else:
#             print("баасы терс болуш керек")
            
# tovar = Tovar("телефон", 25000)
# print(f"товардын аты: {tovar.name}, баасы: {tovar.price} сом")

# tovar.name = "ноутбук"
# tovar.price = 75000
# print(f"товардын аты: {tovar.name}, баасы: {tovar.price} сом")





# class BankCard:
#     def __init__(self, balance, pin):
#         self.__balance = balance
#         self.__pin = pin

#     @property
#     def balance(self):
#         if int(input("PIN-код: ")) == self.__pin:
#             return self.__balance
#         else:
#             print("PIN-код туура эмес!")
#             return None

#     @balance.setter
#     def balance(self, new_balance):
#         if new_balance < 0:
#             print("Баланс терс сан боло албайт!")
#         else:
#             self.__balance = new_balance
#             print("Баланс жаңыланды!")


# bankCard = BankCard(50000, 1234)

# print(bankCard.balance)

# bankCard.balance = -100
# bankCard.balance = 70000
# print(bankCard.balance)





# class Person:
#     def __init__(self, name):
#         self.name = name
        
# class Techer(Person):
#     def __init__(self, name, lesson):
#         super().__init__(name)
#         self.lesson = lesson

# techer = Techer("Айдеми", "Английский")
# print(techer.name)
# print(techer.lesson)





# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
        
# class Manager(Employee):
#     def __init__(self, name, salary):
#         super().__init__(name,salary)
#         self.salary = salary
        
# manager = Manager("Марлен", 2500)
# print(manager.name)
# print(manager.salary)  






# class Shape:
#     def area(self):
#         print("Фигураны эсептелет")

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         print(f"Тегеректин аянты: {3.14 * self.radius ** 2}")

# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         print(f"Тик төрт бурчтуктун аянты: {self.width * self.height}")

# shapes = [Circle(5), Rectangle(4, 6)]

# for shape in shapes:
#     shape.area()





# class Student:
#     def __init__(self, name, age, course):
#         self.name = name
#         self.age = age
#         self.course = course
#     def __str__(self):
#         print(f"аты: {self.name}, жашы: {self.age}, канчанчы курс: {self.course}")
        
# student = Student("Марлен", 16, 2)

# print(Student)