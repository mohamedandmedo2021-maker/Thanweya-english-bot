import sys
import time

class ThanaweyaEnglishBot:
    def __init__(self):
        self.bot_name = "Thanaweya English AI Assistant"
        self.version = "1.0.0"
        
    def greet_user(self):
        print(f"--- Welcome to {self.bot_name} (v{self.version}) ---")
        print("Your ultimate companion for 3rd Secondary English Curriculum!\n")

    def display_menu(self):
        print("Please choose an option:")
        print("1. Grammar & Rules")
        print("2. Vocabulary & Idioms")
        print("3. Practice Quiz (Unit 1)")
        print("4. Exit")

    def run_quiz(self):
        print("\n--- 🧪 Unit 1 Quick Practice ---")
        question = "Q: While I __________ my homework, the phone rang."
        options = ["A) do", "B) was doing", "C) have done", "D) did"]
        
        print(question)
        for opt in options:
            print(opt)
            
        correct_answer = "B"
        print(f"\n[System Logic]: Correct Answer is ({correct_answer}) - Past Continuous interrupted action.")

if __name__ == "__main__":
    bot = ThanaweyaEnglishBot()
    bot.greet_user()
    bot.display_menu()
    bot.run_quiz()
