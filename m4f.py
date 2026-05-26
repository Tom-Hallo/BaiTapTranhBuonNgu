import random

def predict_nums():
    ur_pre_num = int(input("Nhập số dự đoán 2 chữ số: "))

    is_correct_num = True

    while is_correct_num:
        if 10 < ur_pre_num < 100:
            is_correct_num = False
        else:
            print("Chỉ được nhập 2 chữ số")
            ur_pre_num = int(input("Nhập số dự đoán 2 chữ số: "))
    
    while True:
        random_number = random.randint(11,99)
        if ur_pre_num == random_number:
            print("Chúc mừng bạn đã đoán đúng!!!")
            exit()
        else:
            print("Bạn đã đoán sai rồi !!!")
            if ur_pre_num < random_number:
                print("HINT: số bạn nhỏ hơn so với dự đoán")
                ur_pre_num = int(input("Nhập số dự đoán 2 chữ số: "))
            elif ur_pre_num > random_number:
                print("HINT: số bạn lớn hơn so với dự đoán")
                ur_pre_num = int(input("Nhập số dự đoán 2 chữ số: "))

def paper_rock_scissors():
    choices = ["kéo", "búa", "bao"]

    while True:
        print("\n--- KÉO BÚA BAO ---")
        print("1. Kéo")
        print("2. Búa")
        print("3. Bao")
        print("0. Thoát")

        user_choice = int(input("Nhập lựa chọn của bạn: "))

        match user_choice:
            case 1:
                user = "kéo"
            case 2:
                user = "búa"
            case 3:
                user = "bao"
            case 0:
                print("Đã thoát trò chơi Kéo Búa Bao!")
                exit()
            case _:
                print("Nhập sai rồi cu")

        computer = random.choice(choices)

        print(f"Bạn chọn: {user}")
        print(f"Máy chọn: {computer}")

        if user == computer:
            print("Hòa!!!")

        elif (
            (user == "kéo" and computer == "bao") or
            (user == "búa" and computer == "kéo") or
            (user == "bao" and computer == "búa")
        ):
            print("Bạn thắng!!!")

        else:
            print("Bạn thua!!!")

print("-" * 12,"HEHE","-" * 12)
print("1. Đoán số")
print("2. Kéo búa bao")
print("0. Thoát")
print("-" * 27)
opt_num = int(input("Nhập lựa chọn của bạn: "))

match opt_num:
    case 1:
        predict_nums()
    case 2:
        paper_rock_scissors()
    case 0:
        print("Bạn đã thoát trò chơi!!!")
        exit()
    case _:
        print("Nhập sai rồi cu")

