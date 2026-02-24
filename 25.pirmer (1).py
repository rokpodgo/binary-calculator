import random

def prevedi(list_list):
    desetiska = []
    for stevilo in list_list:             
        decimalno = int(stevilo, 2)       
        desetiska.append(decimalno)       
        
    return desetiska

def prevedi_user_list(user_list):
    new_desetiska = []
    for stevilo in user_list:             
        decimalno = int(stevilo, 2)       
        new_desetiska.append(decimalno)       

    return new_desetiska
            

def je_dvojisko(list_list):
    for stevilke in list_list:
        for znak in stevilke:
            if znak != 0 or 1:
                return False
    return True

def right_answers_plus(desetiska): 
    #sestejes stevila originala stevila 
    right_answers_plus_list = []
    for i in range(len(desetiska) - 1):
        vsota = desetiska[i] + desetiska[i + 1]
        right_answers_plus_list.append(vsota)
    return right_answers_plus_list

def right_answers_minus(desetiska):
    #odstevanje stevila originala stevila 
    right_answers_plus_list = []
    for i in range(len(desetiska) - 1):
        vsota = desetiska[i] - desetiska[i + 1]
        right_answers_plus_list.append(vsota)
    return right_answers_plus_list 

    #uporabnik vpisuje stevilke v racuna, program tudi preveri ali je uporabnik napisal v binarnem
def sestevanje(): 
    plus_user_list = []
    for i in range(len(list_list) - 1):
        while True:
            answer = input(f"{list_list[i]} + {list_list[i + 1]} = ")

            if not answer.strip():
                print("Vnos ne sme biti prazen! Poskusi znova.")
                continue

            is_binary = True
            for number in answer:
                if number not in ["0","1"] or number == "":
                    is_binary = False
                    break

            if is_binary:
                plus_user_list.append(answer)
                break
            else: 
                print("Nisi uporabil binarnih stevil za sestevanje.")
                
    return plus_user_list
    

def odstevanje():
    minus_user_list = []
    for i in range(len(list_list) - 1):
        while True:
            if list_list[i]<list_list[i+1]:
                answer = input(f"{list_list[i+1]} - {list_list[i]} = ")
            else:    
                answer = input(f"{list_list[i]} - {list_list[i + 1]} = ")
            
            if not answer.strip():
                print("Vnos ne sme biti prazen! Poskusi znova.")
                continue

            is_binary = True
            for number in answer:
                if number not in ["0","1"] or number == "":
                    is_binary = False
                    break

            if is_binary:
                minus_user_list.append(answer)
                break
            else:       
                print("Nisi uporabil binarnih stevil za sestevanje.")
                
    return minus_user_list

def vnos_v_datoteko():
    points = '*' * stevec

    datoteka1 = open("C:\\Users\\Rok\\Documents\\srednja šola\\OP\\Python vaje\\rezultati.txt", "a", encoding="utf8")
    datoteka1.writelines(f"{name:<10}: {points}\n")
    datoteka1.close()

#naredi datoteko
datoteka = open("C:\\Users\\Rok\\Documents\\srednja šola\\OP\\Python vaje\\stevila.txt","w")
list = []
for i in range(6):
    for i in range(5):
        number = random.randint(0,1)
        list.append(str(number))
    list.append("\n")

list = ''.join(list)
list_list = list.splitlines()

datoteka.writelines(list)
datoteka.close()

while True:
    name = input("Vnesi svoje ime: ")
    if name.isalpha():
        break
    print("Poskuski znova.")

#kaj bos izbral
print("""Imaš možnosti:
1) Seštevanje
2) Odštevanje
3) Izhod
4) Počisti bazo z rezultati""")

desetiska = prevedi(list_list)

izbira = input("Izberi: ")

if izbira=='1':
    stevec = 0
    user_list = sestevanje()
    right_answers_plus_list = right_answers_plus(desetiska)
    new_user_list = prevedi_user_list(user_list)

    for x, y in zip(right_answers_plus_list, new_user_list):
        if x == y:
            stevec += 1

    print(f"Pravilno si odgovoril {stevec} krat.")  
    vnos_v_datoteko()
                            
elif izbira=='2':
    stevec = 0
    user_list = odstevanje()
    right_answers_minus_list = right_answers_minus(desetiska)
    new_user_list = prevedi_user_list(user_list)

    for x, y in zip(right_answers_minus_list, new_user_list):
        if x == y:
            stevec += 1

    print(f"Pravilno si odgovoril {stevec} krat.")  
    vnos_v_datoteko()
    
elif izbira=='3':
    print("Izbral si konec programa.")

elif izbira=='4':
    datoteka1 = open("C:\\Users\\Rok\\Documents\\srednja šola\\OP\\Python vaje\\rezultati.txt", "w", encoding="utf8")
    datoteka1.close()
    
else:
    print("Nisi vnesel pravilne stevilke. Poskusi znova.")
    


#najboljsi 3je
datoteka1 = open("C:\\Users\\Rok\\Documents\\srednja šola\\OP\\Python vaje\\rezultati.txt","r", encoding="utf8")

uporabljeni = []
for i in range(3):
    datoteka1.seek(0)
    max = 0
    ime = ""
    zvezdice = ""
    for line in datoteka1:
        seznam = line.strip().split(":")
        if len(seznam) < 2:
            continue
        if seznam[0] in uporabljeni:
            continue
        if len(seznam[1]) > max:
            max = len(seznam[1])
            ime = seznam[0]
            zvezdice = seznam[1]

    if ime == "" or zvezdice == "":
        break

    print(ime, ":", zvezdice)
    uporabljeni.append(ime)

datoteka1.close()

