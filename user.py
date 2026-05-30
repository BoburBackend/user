
username = "admin"
password = "1234"
urinish = 3
while urinish > 0:
    user = input("Login kiriting: ")
    parol = input("Parol kiriting: ")
    if user == username and parol == password:
        print("✅ Xush kelibsiz!")
        break
    else:
        urinish -= 1
        print(f"❌ Xato! Qolgan urinishlar: {urinish}")
if urinish == 0:
    print("🚫 Siz bloklandingiz!")
    