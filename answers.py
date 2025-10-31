from questions import LINE

answers = [3, 2, 1,1 ]  

a = len(answers)

try:
    if a != LINE():
        raise ValueError("\u274C Questions और Answers की संख्या बराबर नहीं है")
    else:
        print("\u2705 Answers की संख्या सही है")
except ValueError as e:
    print(e)
