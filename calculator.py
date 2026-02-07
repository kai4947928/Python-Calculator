while True:
    a = input("1つ目の数字を入力してください: ")
    b = input("2つ目の数字を入力してください: ")

    a = float(a)
    b = float(b)

    operator = input("計算方法を選択してください(+, -, *, /): ")

    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    elif operator == "/":
        if b == 0:
            print("0は割り算できません")
            continue
        result = a / b
    else:
        print("正しい演算子を入力してください")
        continue

    print("計算結果は", result, "です。")

    again = input("もう一度計算しますか？(y/n): ")
    if again == "n":
        break