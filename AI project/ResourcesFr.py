import customtkinter as ctk


class Toolframe(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master,fg_color="#1E1E1E",width=830,height=640)
        # Music button
        self.music_button = ctk.CTkButton(self, text="Music",text_color="black",
                                      font=("Times New Roman", 30),
                                      fg_color="#AAB3B4",
                                      width=230,
                                      height=30,
                                      corner_radius=10,
                                      hover_color="#2A2A2A",
                                      border_color="black",
                                      border_width=1)
        self.music_button.place(x=270, y=210)
        # Journal Button
        self.journal_button = ctk.CTkButton(self, text="Journalism",text_color="black",
                                       font=("Times New Roman", 30),
                                       fg_color="#AAB3B4", width=230,
                                       height=30,
                                       corner_radius=10,
                                       hover_color="#2A2A2A",
                                       border_color="black",
                                       border_width=1)
        self.journal_button.place(x=270, y=285)




