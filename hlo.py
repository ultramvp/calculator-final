def calculate(s: str) -> int:
    s = s.replace(" ", "")
    first = last = res = 0
    first_operation = "+"
    i = 0
    
    if s[0] == '-':
        s = '0' + s
    
    while i < len(s):
        if s[i].isdigit():
            first = 0
            while i < len(s) and s[i].isdigit():
                first = first * 10 + int(s[i])
                i += 1
            i -= 1

            if first_operation == "+":
                res += first
                last = first
            elif first_operation == "-":
                res -= first
                last = -first
            elif first_operation == "*":
                res -= last
                last = last * first
                res += last
            elif first_operation == "/":
                res -= last
                last = int(last / first)
                res += last

        elif s[i] in "+-*/":
            first_operation = s[i]
        
        i += 1

    return res


a = input("enter user_input: ")
print(calculate(a))
