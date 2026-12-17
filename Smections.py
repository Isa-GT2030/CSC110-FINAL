import tkinter as tk
from tkinter import messagebox
import random
import json

CATEGORIES = [{"category": "LIBRARIES", "color": "#ffde59", "words": ["HILLYER", "NEILSON", "YOUNG", "JOSTEN"]},
              {"category": "STREETS", "color": "#a5c463", "words": ["PROSPECT", "ELM", "GREEN", "STATE"]},
              {"category": "CAMPUS TOUR", "color": "#99c5ff", "words": ["BOOKSTORE", "ART MUSEUM", "BOTANIC GARDEN", "ADMISSIONS"]},
              {"category": "___ DAY", "color": "#ab52c5", "words": ["MOUNTAIN", "IVY", "CROMWELL", "JULIA CHILD"]}]

""" I received Jordan's help with calling other .json files to create three different puzzles."""
def load_categories(file_name):
    with open(file_name, encoding="utf-8") as file:
        return json.load(file)

class Sminections:
    """ I used class notes, AI, and Tkinter guides to learn how to create a proper class and start the game window"""
    def __init__(self, root):
        global CATEGORIES
        self.root = root
        self.root.title("Sminections")
        self.root.geometry("700x500")
        self.root.configure(bg = "white")
        
        
        self.mistakes = 4
        self.selected = []
        self.solved_categories = []

      """Here, Jordan helped me shuffle between my three puzzles"""
        try:
            CATEGORIES = load_categories("game1.json")
            
        except:
            print("file not found, loading default categories")
        
        self.words = [word for group in CATEGORIES for word in group["words"]]
        random.shuffle(self.words)
        
        self.title_label = tk.Label(
            root,
            text="Create FOUR groups of FOUR!",
            font=("Menlo", 14, "bold",),
            bg="white",
        )

        """ I used some Tkinter Python guides on using self.___ and setting up fonts """
        self.title_label.pack(pady=15)
        
        self.solved_frame = tk.Frame(root, bg="white")
        self.solved_frame.pack(fill="x", padx=20)
        
        self.grid_frame = tk.Frame(root, bg="white")
        self.grid_frame.pack(pady=10)
        
        self.mistakes_label = tk.Label(
            root,
            text=f"Mistakes remaining:{'● ' * self.mistakes}",
            font=("Menlo", 12),
            bg="white",
        )
        self.mistakes_label.pack(pady=10)
        
        self.submit_btn = tk.Button(
            root,
            text="Submit",
            font=("Arial", 12, "bold"),
            command=self.check_guess,
            state = "disabled",
            width=12,
            )
        self.submit_btn.pack(pady=10)

            
        
        self.buttons = {}
        self.draw_grid()
        load_categories(self, "game1.json")
    
    """ I used AI to help me create a grid and make the buttons """
    def draw_grid(self):
        for widget in self.grid_frame.winfo_children():
            widget.destroy()
        self.buttons.clear()
        
    
        for index, word in enumerate(self.words):
            row = index // 4
            col = index % 4
        
            btn = tk.Button(
                self.grid_frame,
                text=word,
                width=11,
                height=3,
                font=("Arial", 10, "bold"),
                bg="#efefe6",
                relief="flat",
                command=lambda w=word: self.toggle_word(w),
            )
            btn.grid(row=row, column=col, padx=5, pady=5)
            self.buttons[word] = btn
            
    """ I used Tkinter guides and AI to help me turn the key components of the game into functions """     
    def toggle_word(self,word):
        if word in self.selected:
            self.selected.remove(word)
            self.buttons[word].configure(bg="#efefe6", fg="black")
        
        elif len(self.selected) < 4:
            self.selected.append(word)
            self.buttons[word].configure(bg="#5a594e", fg="white")
        
        if len(self.selected) == 4:
            self.submit_btn.configure(state="normal")
        else:
            self.submit_btn.configure(state="disabled")
    
    def check_guess(self):
        guess_set = set(self.selected)
        
        for group in CATEGORIES:
            if guess_set == set(group["words"]):
                self.handle_correct(group)
                return
        
        for group in CATEGORIES:
            if len(guess_set.intersection(set(group["words"]))) == 3:
                messagebox.showinfo("Close!", "One away...")
                break
        
        self.handle_mistakes()
    
    def handle_correct(self, group):
        category = group["category"]
        words = group["words"]
        color = group["color"]
        
        self.solved_categories.append(category)
        
        banner = tk.Label(
            self.solved_frame,
            text=f"{category}\n{', '.join(words)}",
            font=("Arial", 10, "bold"),
            bg=color,
            height=3,
            pady=5,
        )
        banner.pack(fill="x", pady=3)
        
        
        self.words = [w for w in self.words if w not in words]
        self.selected.clear()
        self.submit_btn.configure(state="disabled")
        self.draw_grid()
        
        if len(self.solved_categories) == 4:
            messagebox.showinfo("You Win!", "Great job solving the puzzle!")
            self.root.destroy()
        
    def handle_mistakes(self):
        self.mistakes -= 1
        self.mistakes_label.configure(
            text=f"Mistakes remaining: {'● ' * self.mistakes}"
        )
        
        
        for word in self.selected:
            self.buttons[word].configure(bg="#efefe6", fg="black")
        self.selected.clear()
        self.submit_btn.configure(state="disabled")
        
        
        if self.mistakes == 0:
            messagebox.showerror("Game Over", "Out of mistakes! Better luck next time :(")
            self.root.destroy()
    
if __name__ == "__main__":
    root = tk.Tk()
    game = Sminections(root)
    root.mainloop()

