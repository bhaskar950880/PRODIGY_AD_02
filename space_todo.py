import tkinter as tk
from tkinter import simpledialog, messagebox
import random

# Star object to simulate moving crystals
class Star:
    def __init__(self, canvas, width, height):
        self.canvas = canvas
        self.x = random.randint(0, width)
        self.y = random.randint(0, height)
        self.size = random.randint(1, 3)
        self.speed = random.uniform(0.5, 2)
        self.star = self.canvas.create_oval(self.x, self.y, self.x + self.size, self.y + self.size, fill='#00ffff', outline='')

    def move(self):
        self.y += self.speed
        if self.y > self.canvas.winfo_height():
            self.y = 0
            self.x = random.randint(0, self.canvas.winfo_width())
        self.canvas.move(self.star, 0, self.speed)

class GamingToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌌 Space Gaming To-Do List")
        self.root.geometry("600x600")
        self.root.resizable(False, False)
                #bhaskar
        
        # Canvas background for animation
        self.canvas = tk.Canvas(root, width=600, height=600, highlightthickness=0, bg="#0d0d0d")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.stars = [Star(self.canvas, 600, 600) for _ in range(60)]
        self.animate_background()

        # Frame for overlay GUI (transparent-feeling)
        self.ui_frame = tk.Frame(self.canvas, bg="#0d0d0d")
        self.canvas.create_window(300, 300, window=self.ui_frame)

        # Title
        self.title_label = tk.Label(self.ui_frame, text="🚀 Gamer's Cosmic To-Do List", font=("Consolas", 18, 'bold'),
                                    fg="#39ff14", bg="#0d0d0d")
        self.title_label.pack(pady=10)


        #bhaskar
        
        # Task List
        self.task_listbox = tk.Listbox(self.ui_frame, font=("Consolas", 14),
                                       bg="#1a1a1a", fg="#00ffcc", width=35, height=10,
                                       selectbackground="#ff00ff", selectforeground="#ffffff")
        self.task_listbox.pack(padx=20, pady=10)

        # Buttons Frame
        self.button_frame = tk.Frame(self.ui_frame, bg="#0d0d0d")
        self.button_frame.pack(pady=10)

        self.add_button = self.create_button("➕ Add Task", self.add_task)
        self.edit_button = self.create_button("🛠️ Edit Task", self.edit_task)
        self.delete_button = self.create_button("❌ Delete Task", self.delete_task)

    def animate_background(self):
        for star in self.stars:
            star.move()
        self.canvas.after(50, self.animate_background)

    def create_button(self, text, command):
        btn = tk.Button(self.button_frame, text=text, font=("Consolas", 12, "bold"),
                        fg="#ffffff", bg="#1f1f1f", activebackground="#45a29e",
                        activeforeground="#ffffff", bd=2, padx=10, pady=5, command=command)
        btn.pack(side=tk.LEFT, padx=10)
        btn.bind("<Enter>", lambda e: btn.config(bg="#4B0082"))
        btn.bind("<Leave>", lambda e: btn.config(bg="#1f1f1f"))
        return btn

    def add_task(self):
        task = simpledialog.askstring("Add Task", "Enter your task:", parent=self.root)
        if task:
            self.task_listbox.insert(tk.END, task)
#bhaskar 
    
    def edit_task(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a task to edit.")
            return
        current_task = self.task_listbox.get(selected)
        new_task = simpledialog.askstring("Edit Task", "Edit your task:", initialvalue=current_task, parent=self.root)
        if new_task:
            self.task_listbox.delete(selected)
            self.task_listbox.insert(selected, new_task)

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a task to delete.")
            return

        #bhaskar
        confirm = messagebox.askyesno("Delete Task", "Are you sure you want to delete this task?")
        if confirm:
            self.task_listbox.delete(selected)

# Launch the app
if __name__ == "__main__":
    root = tk.Tk()
    app = GamingToDoApp(root)
    root.mainloop()
