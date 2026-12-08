import customtkinter as ctk
from PIL import Image







class switch_AI(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master,width=100,height=800,fg_color="#242424") # Initiate Frame and give it a geometry

        # Image for new chat
        img_new = ctk.CTkImage(light_image=Image.open("newchat.png"),size=(12,12)) # Image for the new chat button

        # New Chat Button
        self.new_chat = ctk.CTkButton(self,text="New chat",width=1,
                                      text_color="white",
                                      font=("Times New Roman",14),
                                      image=img_new,
                                      compound="right",
                                      hover_color="#2A2A2A",
                                      fg_color="#242424")
        self.new_chat.place(x=1,y=0) # Place button




