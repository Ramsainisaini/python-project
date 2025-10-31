from questions import questions
from answers import answers

#  UTF Unicode Symbols as codes
RIGHT = "\u2705"
WRONG = "\u274C"    
POINT = "\U0001F449"
TARGET = "\U0001F3AF"   
FEEDBACK = "\U0001F4AC" 
FLAG = "\u26A0" 

score = 0

for i in range(len(questions)):
    for line in questions[i]:
        print(line)

    while True:
        try:
            ans = input(f"{POINT}  आपका जवाब (1/2/3/4 या a/b/c/d): =  ").strip().lower()

            # a/b/c/d support
            if ans in ['a', 'b', 'c', 'd']:
                ans = ['a', 'b', 'c', 'd'].index(ans) + 1
            else:
                ans = int(ans)

            if ans < 1 or ans > 4:
                print(f"{FLAG}  कृपया सिर्फ 1 से 4 में से कोई एक option चुनें!")
                continue

            break

        except ValueError:
            print(f"{FLAG}  Invalid Input! सिर्फ नंबर या a,b,c,d डालें।")

    correct = answers[i]

    if ans == correct:
        print(f"{RIGHT}  सही जवाब! Right Answer")
        score += 1
    else:
        print(f"{WRONG}  गलत जवाब! सही जवाब: {correct}")
        print("-" * 40)

# Final Premium Result (Ultra Style C)
total = len(questions)
accuracy = (score / total) * 100

print("\n" + "=" * 46)
print("QUIZ COMPLETED \n")
print(f"{TARGET} SCORE    : {score} / {total}")
print(f"{RIGHT} ACCURACY  : {accuracy:.0f}%")

if accuracy >= 76:  # kiteni % wale pass hoge
    print(f"RESULT     : PASS {RIGHT}")
else:
    print(f"RESULT     : FAIL {WRONG}")
    print(f"{FEEDBACK} FEEDBACK : TRY AGAIN, YOU CAN DO IT!")
print("=" * 46)
