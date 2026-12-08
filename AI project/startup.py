import customtkinter as ctk

class POPUP(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.geometry("300x150")
        self.title('POPUP')
        # Main starter question
        self.main_question = ctk.CTkLabel(self,
                                          text="How are you feeling today?",
                                          text_color="white",
                                          font=("Times New Roman", 18))
        self.main_question.pack()

        # Happy Button
        self.happy_button = ctk.CTkButton(self,
                                          text="Happy",
                                          fg_color = "#AAB3B4",
                                          hover_color="#242424",
                                          text_color="black",
                                          font=("Times New Roman", 12),
                                          border_color = "black",
                                          border_width=1,corner_radius=5,
                                          height=40,command=self.destroy_popup)
        self.happy_button.place(x=3,y=55)
        # Sad Button
        self.sad_button = ctk.CTkButton(self,
                                          text="Sad",
                                          fg_color="#AAB3B4",
                                          hover_color="#242424",
                                          text_color="black",
                                          font=("Times New Roman", 12),
                                          border_color="black",
                                          border_width=1,corner_radius=5,
                                          height=40,command=self.destroy_popup)
        self.sad_button.place(x=150,y=55)

    # Destroy Popup Function
    def destroy_popup(self):
        POPUP.destroy(self)