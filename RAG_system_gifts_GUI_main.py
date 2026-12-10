import tkinter as tk
from tkinter import messagebox
from RAG_system_gifts_logic import TextExpertSystem

class RAG_Gift_GUI:
    def __init__(self, root, system_logic):
        self.root = root
        self.root.title("RAG система за избор на подарък за рожден ден")
        self.root.geometry("600x450")
        self.root.config(bg="#f7f9fa")

        self.system_logic = system_logic

        # Елементи на графичния интерфейс
        self.title_label = tk.Label(root, text="Интелигентен текстов съветник", font=("Arial", 14, "bold"), bg="#f7f9fa", fg="#2c3e50")
        self.title_label.pack(pady=15)

        self.instruction_label = tk.Label(root, text="Опишете подробно ситуацията или човека в свободен текст: ", font=("Arial", 11), bg="#f7f9fa", fg="#34495e")
        self.instruction_label.pack(anchor="w", padx=30)

        # Текстово поле за описание
        self.user_input_text = tk.Text(root, height=6, width=60, font=("Arial", 11), bd=2, relief=tk.GROOVE)
        self.user_input_text.pack(padx=30, pady=10)

        # Бутон за анализ
        self.search_btn = tk.Button(root, text="Анализирай и предложи подарък", font=("Arial", 11, "bold"),
                                    bg="#2980b9", fg="white", width=30, height=2, relief=tk.FLAT, 
                                    command=self.on_analyze)
        self.search_btn.pack(pady=10)

        # Рамка и етикет за резултата
        self.result_frame = tk.Frame(root, bg="white", bd=2, relief=tk.GROOVE)
        self.result_frame.pack(padx=30, pady=10, fill=tk.BOTH, expand=True)

        self.result_label = tk.Label(self.result_frame, text="Тук ще се появи предложението на системата...", font=("Arial", 11),
                                     bg="white", fg="#27ae60", wraplength=500, justify="center")
        self.result_label.pack(padx=20, pady=20, expand=True)

    def on_analyze(self):
        user_text = self.user_input_text.get("1.0", tk.END).strip()
        if not user_text:
            messagebox.showinfo("Внимание!", "Моля, въведете някакво описание в полето!")
            return

        # Използване на метода за намиране на съвпадение
        result = self.system_logic.find_best_match(user_text)
        self.result_label.config(text=result)

if __name__ == "__main__":
    expert_system = TextExpertSystem("knowledge_base_gifts.json")

    root = tk.Tk()
    app = RAG_Gift_GUI(root, expert_system)
    root.mainloop()