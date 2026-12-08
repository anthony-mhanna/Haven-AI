import customtkinter as ctk
from PIL import Image

class AIPage(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master,fg_color="#2A2A2A",width=740, height=640)

        # The entry widget that includes the box where the user can input their question
        self.user_entry = ctk.CTkEntry(self,
                                       width=225,
                                       height=30,
                                       text_color="white",
                                       font=("Times New Roman", 15),
                                       fg_color="#303030",
                                       corner_radius=7,
                                       border_color="#AAB3B4",
                                       border_width=1)
        self.user_entry.place(x=295,y=600)

        img_send = ctk.CTkImage(light_image=Image.open("newsendbutton.png"),size=(24,24))
        self.send_button = ctk.CTkButton(self,
                                         width=20,
                                         height=30,
                                         image=img_send,
                                         text="",
                                         hover_color="black",
                                         fg_color="#2A2A2A"
                                         )

        self.send_button.image = img_send
        self.send_button.place(x=525, y=598)