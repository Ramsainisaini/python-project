try:
    questions = [
        [ "1. Python में exception क्या होता है?",
            "(Python में exception का मतलब क्या है?)",
            "1) एक सिंटैक्स त्रुटि",
            "2) एक लॉजिकल त्रुटि",
            "3) एक त्रुटि जो प्रोग्राम को रोक देती है",
            "4) एक चेतावनी संदेश"
        ],
        ["2. 3 + 2 * 2 का आउटपुट क्या होगा?",
            "(3 + 2 * 2 का सही उत्तर?)",
            "1) 10",
            "2) 7",
            "3) 9",
            "4) 12"
        ],
        ["3. इनमें से कौन सा एक Python डेटा टाइप है?",
            "1) integer",
            "2) number",
            "3) digit",
            "4) real"
        ],["4. Python में 'list' क्या होती है?",
            "(Python में list का मतलब क्या है?)",
            "1) एक प्रकार का loop",
            "2) एक डेटा टाइप जो ordered और changeable होता है",
            "3) एक error handling method",
            "4) एक mathematical function"
        ]

    ]
    print("Questions list तैयार है \u2705")
    print("  "  )
    a = len (questions)
    print("questions =", a)
    print("  ")
except Exception as e:
    print("❌ Questions list में कोई त्रुटि है:", e)

def LINE():
    return len(questions) 
