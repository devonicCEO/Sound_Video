import tkinter as tk

class DevonicMatrixGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Devonic - Matrix Lyric Engine")
        self.root.geometry("800x600")
        self.root.configure(bg="#000000") 
        
        self.text_widget = tk.Text(
            root,
            bg="#000000",
            fg="#00FF41", 
            font=("Consolas", 16, "bold"), 
            wrap=tk.WORD,
            state=tk.DISABLED,
            padx=50,
            pady=50,
            borderwidth=0,
            highlightthickness=0
        )
        self.text_widget.pack(fill=tk.BOTH, expand=True)
        
        self.text_widget.tag_config("smith_white", foreground="#E0E0E0") 
        self.text_widget.tag_config("matrix_green", foreground="#00FF41") 
        self.text_widget.tag_config("glitch_red", foreground="#FF0000", font=("Consolas", 18, "bold")) 
        
        self.lines = [
            ("Neden Bay Anderson? Neden, neden, neden?", "smith_white", 800), 
            ("Bunu neden yapıyorsun?", "smith_white", 600),
            ("Niye ayağa kalkıyorsun? Niye kavga ediyorsun?", "smith_white", 700),
            ("İnandığın şeyler için savaştığını mı sanıyorsun?", "smith_white", 1000),
            ("", "", 500), 
            ("Özgürlük mü? Gerçek mi?", "matrix_green", 600),
            ("Belki de barış, ya da sevgi olabilir mi?", "matrix_green", 1200),
            ("", "", 500), 
            ("Hepsi birer yanılsama Bay Anderson...", "glitch_red", 800),
            ("Algıdaki aldanmalar.", "glitch_red", 700),
            ("Herhangi bir anlamı olmayan bir varoluşu,", "glitch_red", 600),
            ("ümitsizce haklı çıkarmaya çalışan...", "glitch_red", 500),
            ("Zayıf insan zekasının ürettiği geçici kuruntular!", "glitch_red", 1500),
            ("", "", 200),
            ("Zaten sevgi gibi zavallı bir kavramı,", "smith_white", 400),
            ("ancak insan zekası icat edebilirdi.", "smith_white", 2000),
            ("", "", 10),
            ("Devonic System: Re-indexed.", "matrix_green", 1000), 
        ]

        self.current_line = 0
        self.current_char = 0
        self.root.after(1500, self.type_text)
    
    def type_text(self):
        if self.current_line >= len(self.lines):
            return
        
        text, color, delay_after = self.lines[self.current_line]
        
        if self.current_char < len(text):
            self.text_widget.config(state=tk.NORMAL)
            self.text_widget.insert(tk.END, text[self.current_char], color)
            self.text_widget.config(state=tk.DISABLED)
            self.text_widget.see(tk.END)
            
            self.current_char += 1
            
            self.root.after(40, self.type_text)
        else:
            self.text_widget.config(state=tk.NORMAL)
            self.text_widget.insert(tk.END, "\n")
            self.text_widget.config(state=tk.DISABLED)
            
            self.current_line += 1
            self.current_char = 0
            
            self.root.after(delay_after, self.type_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = DevonicMatrixGUI(root)
    root.mainloop()