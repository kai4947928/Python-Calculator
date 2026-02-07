while True:    
    operator = input("計算方法を選択してね(+, -, *, /): ")

    if operator not in ["+", "-", "*", "/"]:
        print("正しい演算子を入力してください")
        continue
        
    if operator == "+":
        result = 0
    elif operator == "*":
        result = 1
    else:
        result = None
        
    while True:
        value = input("数字を入力してね: ")
        number = float(value)
        
        if number == 0:
            break
        
        if result is None:
            result = number
        else:
            if operator == "+":
                result += number
            elif operator == "-":
                result -= number
            elif operator == "*":
                result *= number
            elif operator == "/":
                if number == 0:
                    print("0は割り算できません")
                    continue
                result /= number
                
    print("計算結果は", result, "です。")
    
    again = input("もう一度計算しますか？(y/n): ")
    if again == "n":
        break