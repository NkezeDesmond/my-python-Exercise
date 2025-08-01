import string
# list of my 20+ common password
COMMON_PASSWORD = [
    "123456", "password", "123456789", "qwerty", "12345678",
    "111111", "123123", "abc123", "password", "admin",
    "iloveyou", "1234", "welcome", "desmond", "dragon",
    "football", "letmein", "nkeze", "sunshine", "qwerty123",
    "654321", "nkezedesmond", "1q2w3e4r", "passw0rd"
]

# check password criteria
def analyze_password(password):
    score = 0
    suggestion = []
    # criteria 1: length
    if len(password) >=8:
        score += 20
    else:
        suggestions:append("Make your password at least 8 characters long.")
        
    # criteria 2
    if any(char.isupper() for char in password):
        score +=20
    else:
        suggestion.append("Add at least one Uppercase letter (a-z).")
    
    # criteria 3
    if any(char.islower() for char in password):
        score +=20
    else:
        suggestions.append("add at least one lowercase letter  (a-z,).")
    
    # criteria 4
    if any(char.isdigit() for char in password):
        score += 20 
    else:
        suggestions.append("Include at least one number (0-9).")
    
    # criteria 5 special chars
    special_chars = "!@#$$%&^*"
    if any(char in special_chars for char in password):
        score +=20
    else:
        suggestions.append("Add at least one special character (!@#$%^&*).")
    # criteria 6: common  password check out
    if password.lower() not in COMMON_PASSWORD:
        score += 20
    else:
        suggestions.append("Avoid using common password like '123456' or 'password'.")
    return score, suggestions 
# determine strength level based on score 
def strength_level(score):
    if score <=40 
        return "weak"
    elif score <=60
        return "Fair"
    elif score <=80 
        return "Good"
    elif score <=100
        return "strong"
    else:
        return "Excellent"
# main interactive prompt
def main():
    print("🔐 PASSWORD SECURITY ANALYZER 🔏")
    
    while True:
        password = input("\nEnter a password to analyze (or type 'exit' to quit):")
        if password.lower() == 'exit':
            print("Exiting Password Analyzer. stay secure! 🔐")
            break
        score, suggestion = analyzer_password(password)
        level = strength_level(score)
        
        print(f"\n🧠 password Score: {score}/120")
        print(f"💪 Strength level: {level}")
        if suggestion:
            print("\n Suggestions to improve your password:")
            for s in suggestions:
                print("🛑", s)
        else:
            print("👋🏻 your password meets all recommended criteria!")
if __name__ =="__main__":
    main()