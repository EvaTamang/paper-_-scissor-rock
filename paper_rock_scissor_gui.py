"""
Rock Paper Scissors game with a GUI using Tkinter.
Player clicks buttons to choose rock, paper, or scissors,
and plays against a computer with random selections.
Score tracking shows wins for both player and computer.
"""

import random
import tkinter as tk
from tkinter import font

class RockPaperScissorsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("500x700")
        self.root.configure(bg="#2c3e50")
        
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.total_rounds = 0
        
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title_font = font.Font(family="Arial", size=24, weight="bold")
        title_label = tk.Label(self.root, text="Rock Paper Scissors", 
                              font=title_font, bg="#2c3e50", fg="#ecf0f1")
        title_label.pack(pady=20)
        
        # Score display
        score_font = font.Font(family="Arial", size=16)
        self.score_label = tk.Label(self.root, 
                                    text=f"Player: {self.player_score}  |  Computer: {self.computer_score}",
                                    font=score_font, bg="#2c3e50", fg="#ecf0f1")
        self.score_label.pack(pady=10)
        
        # Detailed scoreboard frame
        scoreboard_frame = tk.Frame(self.root, bg="#34495e", relief=tk.RIDGE, borderwidth=2)
        scoreboard_frame.pack(pady=10, padx=20, fill=tk.X)
        
        scoreboard_title_font = font.Font(family="Arial", size=12, weight="bold")
        scoreboard_label = tk.Label(scoreboard_frame, text="Detailed Scoreboard", 
                                    font=scoreboard_title_font, bg="#34495e", fg="#ecf0f1")
        scoreboard_label.pack(pady=5)
        
        # Stats display
        stats_font = font.Font(family="Arial", size=11)
        self.stats_label = tk.Label(scoreboard_frame, 
                                    text=f"Rounds Played: {self.total_rounds} | Wins: {self.player_score} | Losses: {self.computer_score} | Ties: {self.ties}",
                                    font=stats_font, bg="#34495e", fg="#ecf0f1")
        self.stats_label.pack(pady=5)
        
        # Win percentage display
        self.percentage_label = tk.Label(scoreboard_frame, 
                                         text="Win Rate: 0.0% | Loss Rate: 0.0% | Tie Rate: 0.0%",
                                         font=stats_font, bg="#34495e", fg="#ecf0f1")
        self.percentage_label.pack(pady=5)
        
        # Choice buttons frame
        button_frame = tk.Frame(self.root, bg="#2c3e50")
        button_frame.pack(pady=30)
        
        button_font = font.Font(family="Arial", size=14, weight="bold")
        
        # Rock button
        rock_btn = tk.Button(button_frame, text="🪨\nRock", font=button_font,
                            width=10, height=4, bg="#e74c3c", fg="white",
                            command=lambda: self.play_round('rock'))
        rock_btn.grid(row=0, column=0, padx=10)
        
        # Paper button
        paper_btn = tk.Button(button_frame, text="📄\nPaper", font=button_font,
                             width=10, height=4, bg="#3498db", fg="white",
                             command=lambda: self.play_round('paper'))
        paper_btn.grid(row=0, column=1, padx=10)
        
        # Scissors button
        scissors_btn = tk.Button(button_frame, text="✂️\nScissors", font=button_font,
                                width=10, height=4, bg="#2ecc71", fg="white",
                                command=lambda: self.play_round('scissors'))
        scissors_btn.grid(row=0, column=2, padx=10)
        
        # Result display
        result_font = font.Font(family="Arial", size=14)
        self.result_label = tk.Label(self.root, text="Choose your weapon!", 
                                     font=result_font, bg="#2c3e50", fg="#ecf0f1",
                                     wraplength=450, justify="center")
        self.result_label.pack(pady=30)
        
        # Computer choice display
        self.computer_label = tk.Label(self.root, text="", 
                                       font=result_font, bg="#2c3e50", fg="#ecf0f1")
        self.computer_label.pack(pady=10)
        
        # Reset button
        reset_btn = tk.Button(self.root, text="Reset Score", font=button_font,
                             bg="#95a5a6", fg="white", command=self.reset_game)
        reset_btn.pack(pady=20)
    
    def get_computer_choice(self):
        return random.choice(['rock', 'paper', 'scissors'])
    
    def determine_winner(self, player, computer):
        if player == computer:
            return 'tie'
        elif (player == 'rock' and computer == 'scissors') or \
             (player == 'paper' and computer == 'rock') or \
             (player == 'scissors' and computer == 'paper'):
            return 'player'
        else:
            return 'computer'
    
    def play_round(self, player_choice):
        computer_choice = self.get_computer_choice()
        
        # Display computer choice
        choice_emoji = {'rock': '🪨', 'paper': '📄', 'scissors': '✂️'}
        self.computer_label.config(text=f"Computer chose: {choice_emoji[computer_choice]} {computer_choice.capitalize()}")
        
        # Determine winner
        winner = self.determine_winner(player_choice, computer_choice)
        
        # Update total rounds
        self.total_rounds += 1
        
        # Update scores and display result
        if winner == 'player':
            self.player_score += 1
            result_text = "🎉 You win this round!"
            result_color = "#2ecc71"
        elif winner == 'computer':
            self.computer_score += 1
            result_text = "😔 Computer wins this round!"
            result_color = "#e74c3c"
        else:
            self.ties += 1
            result_text = "🤝 It's a tie!"
            result_color = "#f39c12"
        
        self.result_label.config(text=result_text, fg=result_color)
        self.score_label.config(text=f"Player: {self.player_score}  |  Computer: {self.computer_score}")
        
        # Update detailed scoreboard
        self.update_scoreboard()
    
    def update_scoreboard(self):
        """Update the detailed scoreboard with current statistics."""
        # Update stats text
        self.stats_label.config(
            text=f"Rounds Played: {self.total_rounds} | Wins: {self.player_score} | Losses: {self.computer_score} | Ties: {self.ties}"
        )
        
        # Calculate percentages
        if self.total_rounds > 0:
            win_rate = (self.player_score / self.total_rounds) * 100
            loss_rate = (self.computer_score / self.total_rounds) * 100
            tie_rate = (self.ties / self.total_rounds) * 100
            
            self.percentage_label.config(
                text=f"Win Rate: {win_rate:.1f}% | Loss Rate: {loss_rate:.1f}% | Tie Rate: {tie_rate:.1f}%"
            )
    
    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.total_rounds = 0
        self.score_label.config(text=f"Player: {self.player_score}  |  Computer: {self.computer_score}")
        self.result_label.config(text="Choose your weapon!", fg="#ecf0f1")
        self.computer_label.config(text="")
        self.update_scoreboard()

def main():
    root = tk.Tk()
    game = RockPaperScissorsGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
