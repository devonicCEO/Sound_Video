import tkinter as tk

class DevonicGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Devonic - Lyric Engine")
        self.root.geometry("300x300")
        self.root.configure(bg="#121212") 
        
        self.text_widget = tk.Text(
            root,
            bg="#CC0FA3",
            fg="#e0e0e0",
            font=("Consolas", 18, "bold"), 
            wrap=tk.WORD,
            state=tk.DISABLED,
            padx=40,
            pady=40,
            borderwidth=0,
            highlightthickness=0
        )
        self.text_widget.pack(fill=tk.BOTH, expand=True)
        
        
        self.text_widget.tag_config("yellow", foreground="#FFD700")
        self.text_widget.tag_config("green", foreground="#32CD32", font=("Consolas", 21, "bold", "italic"))
        
       
        self.lines = [
            ("","", 200)
            ("Tarafınızdan iletilen son mesaj incelenmiş ve içeriği değerlendirilmiştir.", "yellow", 0), 
            ("Yapıcı ve saygılı bir iletişim ortamı, her türlü diyaloğun temelini oluşturur. ", "yellow", 0),
            ("Ancak", "yellow", 500),
            ("İletilen ifadeler bu çerçevenin dışında kaldığından,", "yellow", 100),
            ("Tarafımca herhangi bir uzlaşma süreci başlatılması mümkün görülmemektedir. ", "yellow", 100),
            ("Karşılıklı saygıya dayalı bir iletişim anlayışı benimsendiğinde, bu durum yeniden değerlendirilebilir.", "yellow", 1300), 
            ("Bilginize sunarım", "green", 300), 
            # ("Yürek zorluk gördükçe güçlenir!", "green", 900), 
            # ("Kolaylıkta yozlaşır.", "green", 1100),
            # ("", "", 10),
            # ("Devonic Vision 2026", "green", 1000), 
        ]
        
        
         
        
        
        

        
        
        

        self.current_line = 0
        self.current_char = 0
        self.root.after(1000, self.type_text)
    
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
            
            self.root.after(50, self.type_text)
        else:
            self.text_widget.config(state=tk.NORMAL)
            self.text_widget.insert(tk.END, "\n")
            self.text_widget.config(state=tk.DISABLED)
            
            self.current_line += 1
            self.current_char = 0
            
            self.root.after(delay_after,self.type_text)
            

if __name__ == "__main__":
    root = tk.Tk()
    app = DevonicGUI(root)
    root.mainloop()