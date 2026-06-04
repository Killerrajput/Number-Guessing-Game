import tkinter as tk
from tkinter import ttk, messagebox
import random


class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Number Guessing Game")
        self.root.geometry("500x600")
        self.root.configure(bg="#1a1a2e")
        self.root.resizable(False, False)

        # Game variables
        self.secret_number = 0
        self.min_num = 1
        self.max_num = 100
        self.max_attempts = 7
        self.attempts = 0
        self.hint_used = False

        # Statistics
        self.stats = {
            "games_played": 0,
            "games_won": 0,
            "games_lost": 0,
            "best_attempts": float("inf"),
        }

        self.create_widgets()
        self.show_start_screen()

    def create_widgets(self):
        # Main frame
        self.main_frame = tk.Frame(self.root, bg="#1a1a2e")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Title
        self.title_label = tk.Label(
            self.main_frame,
            text="🎯 NUMBER GUESSING GAME 🎯",
            font=("Helvetica", 20, "bold"),
            bg="#1a1a2e",
            fg="#e94560",
        )
        self.title_label.pack(pady=10)

        # Status label
        self.status_label = tk.Label(
            self.main_frame, text="", font=("Helvetica", 14), bg="#1a1a2e", fg="#0f3460"
        )
        self.status_label.pack(pady=5)

        # Game info frame
        self.info_frame = tk.Frame(self.main_frame, bg="#16213e", relief="solid", bd=2)
        self.info_frame.pack(pady=10, fill="x")

        self.range_label = tk.Label(
            self.info_frame,
            text="Range: 1 - 100",
            font=("Helvetica", 12),
            bg="#16213e",
            fg="#eaeaea",
        )
        self.range_label.pack(pady=5)

        self.attempts_label = tk.Label(
            self.info_frame,
            text="Attempts: 0/7",
            font=("Helvetica", 12),
            bg="#16213e",
            fg="#eaeaea",
        )
        self.attempts_label.pack(pady=5)

        # Message display
        self.message_label = tk.Label(
            self.main_frame,
            text="Welcome! Select difficulty to start.",
            font=("Helvetica", 16, "bold"),
            bg="#1a1a2e",
            fg="#00fff5",
            wraplength=400,
        )
        self.message_label.pack(pady=20)

        # Feedback label
        self.feedback_label = tk.Label(
            self.main_frame, text="", font=("Helvetica", 14), bg="#1a1a2e", fg="#ff6b6b"
        )
        self.feedback_label.pack(pady=5)

        # Input frame
        self.input_frame = tk.Frame(self.main_frame, bg="#1a1a2e")
        self.input_frame.pack(pady=10)

        self.guess_entry = tk.Entry(
            self.input_frame,
            font=("Helvetica", 16),
            width=15,
            justify="center",
            bg="#16213e",
            fg="#00fff5",
            insertbackground="#00fff5",
        )
        self.guess_entry.pack(side="left", padx=5)

        self.guess_button = tk.Button(
            self.input_frame,
            text="GUESS",
            font=("Helvetica", 12, "bold"),
            bg="#e94560",
            fg="white",
            activebackground="#ff6b6b",
            activeforeground="white",
            command=self.make_guess,
            width=10,
        )
        self.guess_button.pack(side="left", padx=5)

        # Hint button
        self.hint_button = tk.Button(
            self.main_frame,
            text="💡 USE HINT (-2 attempts)",
            font=("Helvetica", 10),
            bg="#f39c12",
            fg="white",
            activebackground="#e67e22",
            command=self.use_hint,
            state="disabled",
        )
        self.hint_button.pack(pady=10)

        # Difficulty selection frame
        self.difficulty_frame = tk.Frame(self.main_frame, bg="#1a1a2e")
        self.difficulty_frame.pack(pady=10)

        self.difficulty_label = tk.Label(
            self.difficulty_frame,
            text="Select Difficulty:",
            font=("Helvetica", 14, "bold"),
            bg="#1a1a2e",
            fg="#eaeaea",
        )
        self.difficulty_label.grid(row=0, column=0, columnspan=5, pady=10)

        difficulties = [
            ("EASY\n1-50\n8 attempts", self.set_easy),
            ("MEDIUM\n1-100\n7 attempts", self.set_medium),
            ("HARD\n1-100\n5 attempts", self.set_hard),
            ("EXTREME\n1-500\n6 attempts", self.set_extreme),
        ]

        for i, (text, command) in enumerate(difficulties):
            btn = tk.Button(
                self.difficulty_frame,
                text=text,
                font=("Helvetica", 10),
                bg="#16213e",
                fg="#00fff5",
                activebackground="#0f3460",
                activeforeground="#00fff5",
                command=command,
                width=12,
                height=3,
            )
            btn.grid(row=1, column=i, padx=5, pady=5)

        # Bottom buttons
        self.bottom_frame = tk.Frame(self.main_frame, bg="#1a1a2e")
        self.bottom_frame.pack(pady=15, side="bottom")

        self.stats_button = tk.Button(
            self.bottom_frame,
            text="📊 STATS",
            font=("Helvetica", 10, "bold"),
            bg="#3498db",
            fg="white",
            command=self.show_stats,
        )
        self.stats_button.pack(side="left", padx=5)

        self.new_game_button = tk.Button(
            self.bottom_frame,
            text="🔄 NEW GAME",
            font=("Helvetica", 10, "bold"),
            bg="#27ae60",
            fg="white",
            command=self.new_game,
        )
        self.new_game_button.pack(side="left", padx=5)

    def show_start_screen(self):
        self.message_label.config(text="Welcome! Select a difficulty level to start!")
        self.feedback_label.config(text="")
        self.guess_entry.config(state="disabled")
        self.hint_button.config(state="disabled")

    def set_easy(self):
        self.min_num, self.max_num, self.max_attempts = 1, 50, 8
        self.start_game()

    def set_medium(self):
        self.min_num, self.max_num, self.max_attempts = 1, 100, 7
        self.start_game()

    def set_hard(self):
        self.min_num, self.max_num, self.max_attempts = 1, 100, 5
        self.start_game()

    def set_extreme(self):
        self.min_num, self.max_num, self.max_attempts = 1, 500, 6
        self.start_game()

    def start_game(self):
        self.secret_number = random.randint(self.min_num, self.max_num)
        self.attempts = 0
        self.hint_used = False

        self.range_label.config(text=f"Range: {self.min_num} - {self.max_num}")
        self.attempts_label.config(
            text=f"Attempts: {self.attempts}/{self.max_attempts}"
        )
        self.message_label.config(text="Guess the secret number!")
        self.feedback_label.config(text="")

        self.guess_entry.config(state="normal")
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()

        self.hint_button.config(state="normal")

        # Bind Enter key
        self.guess_entry.bind("<Return>", lambda e: self.make_guess())

    def make_guess(self):
        try:
            guess = int(self.guess_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number!")
            return

        # Check range
        if guess < self.min_num or guess > self.max_num:
            messagebox.showwarning(
                "Out of Range",
                f"Please enter a number between {self.min_num} and {self.max_num}!",
            )
            return

        self.attempts += 1
        remaining = self.max_attempts - self.attempts

        self.attempts_label.config(
            text=f"Attempts: {self.attempts}/{self.max_attempts}"
        )
        self.guess_entry.delete(0, tk.END)

        # Check guess
        if guess == self.secret_number:
            self.game_won()
        elif self.attempts >= self.max_attempts:
            self.game_lost()
        elif guess < self.secret_number:
            self.feedback_label.config(
                text=f"⬆️ TOO LOW! Try a higher number.", fg="#00fff5"
            )
            self.check_close(guess, "low")
        else:
            self.feedback_label.config(
                text=f"⬇️ TOO HIGH! Try a lower number.", fg="#ff6b6b"
            )
            self.check_close(guess, "high")

        # Disable hint after using
        if self.attempts > 0:
            self.hint_button.config(state="disabled")

    def check_close(self, guess, direction):
        diff = abs(self.secret_number - guess)
        if diff <= 5:
            self.message_label.config(
                text="🔥 VERY CLOSE! You're within 5!", fg="#f39c12"
            )
        elif diff <= 10:
            self.message_label.config(text="🙂 Getting warmer!", fg="#27ae60")
        else:
            self.message_label.config(text="Keep trying!", fg="#00fff5")

    def use_hint(self):
        if self.hint_used:
            messagebox.showinfo("Hint Used", "You have already used your hint!")
            return

        self.hint_used = True
        self.attempts += 2
        remaining = self.max_attempts - self.attempts

        self.attempts_label.config(
            text=f"Attempts: {self.attempts}/{self.max_attempts}"
        )
        self.hint_button.config(state="disabled")

        # Generate hint
        hint_text = ""
        if self.secret_number % 2 == 0:
            hint_text = "💡 The number is EVEN"
        else:
            hint_text = "💡 The number is ODD"

        hint_text += f"\n💡 The number is between {max(self.min_num, self.secret_number-20)} and {min(self.max_num, self.secret_number+20)}"

        self.message_label.config(text=hint_text, fg="#f39c12")

        if remaining <= 0:
            self.game_lost()

    def game_won(self):
        self.stats["games_played"] += 1
        self.stats["games_won"] += 1
        if self.attempts < self.stats["best_attempts"]:
            self.stats["best_attempts"] = self.attempts

        self.guess_entry.config(state="disabled")
        self.hint_button.config(state="disabled")

        efficiency = (1 - (self.attempts / self.max_attempts)) * 100

        if efficiency >= 80:
            rating = "⭐⭐⭐ S-PERFECT! ⭐⭐⭐"
        elif efficiency >= 60:
            rating = "⭐⭐ EXCELLENT! ⭐⭐"
        elif efficiency >= 40:
            rating = "⭐ GOOD JOB! ⭐"
        else:
            rating = "👍 KEEP PRACTICING!"

        self.feedback_label.config(text=f"🎉 CORRECT! 🎉", fg="#27ae60")
        self.message_label.config(
            text=f"🏆 CONGRATULATIONS!\nYou guessed in {self.attempts} attempts!\n{rating}\nEfficiency: {efficiency:.1f}%",
            fg="#27ae60",
        )

        messagebox.showinfo(
            "🎉 YOU WIN!",
            f"Correct! The number was {self.secret_number}\n"
            f"You guessed it in {self.attempts} attempts!\n"
            f"{rating}",
        )

    def game_lost(self):
        self.stats["games_played"] += 1
        self.stats["games_lost"] += 1

        self.guess_entry.config(state="disabled")
        self.hint_button.config(state="disabled")

        self.feedback_label.config(text="❌ GAME OVER ❌", fg="#e94560")
        self.message_label.config(
            text=f"💀 You ran out of attempts!\nThe number was: 🎯 {self.secret_number} 🎯",
            fg="#e94560",
        )

        messagebox.showinfo(
            "💀 GAME OVER",
            f"You've run out of attempts!\n"
            f"The secret number was: {self.secret_number}",
        )

    def new_game(self):
        self.message_label.config(text="Select a difficulty to start!", fg="#00fff5")
        self.feedback_label.config(text="")
        self.attempts_label.config(text="Attempts: 0/7")
        self.range_label.config(text="Range: -")
        self.guess_entry.config(state="disabled")
        self.guess_entry.delete(0, tk.END)
        self.hint_button.config(state="disabled")

    def show_stats(self):
        stats_text = f"""📊 YOUR STATISTICS

Games Played: {self.stats['games_played']}
Games Won: {self.stats['games_won']}
Games Lost: {self.stats['games_lost']}
"""
        if self.stats["games_played"] > 0:
            win_rate = (self.stats["games_won"] / self.stats["games_played"]) * 100
            stats_text += f"Win Rate: {win_rate:.1f}%\n"

        if self.stats["best_attempts"] != float("inf"):
            stats_text += f"Best Performance: {self.stats['best_attempts']} attempts"

        messagebox.showinfo("📊 Statistics", stats_text)


def main():
    root = tk.Tk()
    game = NumberGuessingGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
