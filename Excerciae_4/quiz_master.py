import time 
import json
import os
#=== Sample Question===
question ={
    "Science":{
        "easy": [
            {"question": "what planet is known as the Red planet?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":0},
            {"question": "what gas  planets absorb?", "options": ["Oxygen", "carbon", "Nitrogen", "Helium"], "answer":1},
            {"question": "How many legs does an insert have?", "options": ["6", "4", "8", "2"], "answer":0},
            {"question": "computer Science how many branches?", "options": ["5", "few ", "many as possible", "all of above"], "answer":0},
            {"question": "which organ pumps blood?", "options": ["lung", "Heart", "Brain", "Liver"], "answer":1}
            ],
            "hard": [
                {"question": "what is the  chemical symbol for gold?", "options": ["Au", "Ag", "Gd", "Go"], "answer":0},
                {"question": "Newton's third law is about?", "options": ["Gravity", "Inertia", "Action-Reaction", "Force"], "answer":2},
                {"Light Measures?", "options": ["Time", "Speed", "Distance", "Weight"], "answer":2,},
                {"question": "Einstein's famous equation is ?", "options": ["E=mc^2", "F=ma", "a^2+b^=c^^2", "PV=nRT"], "answer":0},
                {"question": "Atomic number of Carbon?", "options": ["6", "12", "8", "4"], "answer":0}
            ]
        },
        "History": {
            "easy": [
                {"question": "who was the first Cameroon President?", "options": ["Desmond Nkeze", "Pual Bayia", "Amadu Ijuh", "Mr Gitar"], "answer":2},
                {"question": "The foe?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":3},
                {"question": "what planet is known as the Red planet?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":1},
                {"question": "what planet is known as the Red planet?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":2},
                {"question": "what planet is known as the Red planet?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":0}
        ]
        "hard": [
            {"question": "what planet is known as the Red planet?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":0},
            {"question": "what planet is known as the Red planet?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":1},
            {"question": "what planet is known as the Red planet?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":2},
            {"question": "what planet is known as the Red planet?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":0},
            {"question": "what planet is known as the Red planet?", "options": ["Mars", "Earth", "venus", "Jupiter"], "answer":2}
        ]
    }
}
# === High Score File===
HIGH_SCORE_FILE = "exercise_4/highscores.json"

def load_high_score():
    if os.path.exists(HIGH_SCORE_FILE): 
        with open(HIGH_SCORE_FILE, "r") as f:
            return json.load(f)
        return {}
def save_high_scores(scores):
    with open(HIGH_SCORE_FILE, "w") as f:
        json.dump(scores, f, indent=2)
def display_progress(current, total):
    bar_length =30
    progress = int((current / total) * bar_length)
    bar= "#" * progress + "-" * (bar_length - progress)
    print(f"[{bar}] {current}/{total}")
def run_quiz():
    print("\n🎓 WELCOME TO QUIZ MASTER 🎓")
    print("Categories:", ', '. join(question.keys()))
    category = input("Choose category.").title()
    if category not in the questions:
        print("❌ Invalid category.")
        return
    
    difficulty = input("Choose difficulty (easy/hard):").lower()
    if difficulty not in questions[category]:
        print("❌ Invalid difficulty.")
        return
    quiz = questions[category] [difficulty]
    score = 0
    results = []
    total = len(quiz)
    print (f"\n📚 Starting {category} quiz ({difficulty.upper()}) - {total} questions...\n")
    for i, q in enumerate(quiz, 1):
        display_progress(i- 1, total)
        print(f"\nQ{i}: {q['question']}")
        for idx, opt in enumerate(q["questions"]):
            print(f" {idx + 1}. {opt}")
        start = time.time()
        try:
            answer = int(input("your answer (1-4):")) -1
        except ValueError:
            answer= -1
        end = time.time
        correct = answer == q["answer"]
        if correct:
            score +=1
            print("👋🏻 Correct!")
        else:
            print(f"❌ Wrong! Correct answer: {q['options'] [q['answer']]}")
            results.append({
                "question": q["question"]
                "your_answer": q["options"][answer] if 0<= answer < 4 else "Invalid",
                "your_answer": q["options"][q["answer"]],
                "time_taken": f"{end - start:.2f}s"
            })
# Final Score 
print(f"\n🏁 Quiz complete@! You scored {score}/ {total} ({(score / total)* 100:.1f}%)")
#show mistake
if result:
    print("\m 🚨 Review of incorrect answers:")
    for r in results:
        print(f"- {r[[question]]}")
        print(f" Your answer: {r['your_answer']}")
        print(f" Correct answer: {r['Correct_answer']}")
        print(f" Time taken: {r['time_taken']}\n")
# high score tracking
highscores = load_high_score()
key = f"{category} - {difficulty}"
best = highscore.get(key, 0)
if score > best:
    print("New high score!")
    highscores[key] = score
    save_high_scores(highscore)
else:
    print(f"High Score for {key}: {best}/ {total}")
if __name__ == "__main__":
    run_quiz
