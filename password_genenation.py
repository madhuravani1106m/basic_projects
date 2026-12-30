import random
letters=['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
digits=['1','2','3','4','5','6','7','8','9','0']
symbols=['!','#','$','%','&','(',')','*','+']
n_letter=int(input("Enter the number of letters:\n"))
n_digits=int(input("Enter the number of digits:\n"))
n_symbols=int(input("Enter the number of symbols:\n"))
password=""
random_letters=random.choices(letters,k=n_letter)
password+="".join(random_letters)
random_numbers=random.choices(digits,k=n_digits)
password+="".join(random_numbers)
random_symbols=random.choices(symbols,k=n_symbols)
password+="".join(random_symbols)
print(password)
password_list=list(password)
random.shuffle(password_list)
password="".join(password_list)
print(password)