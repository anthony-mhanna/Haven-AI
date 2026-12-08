import customtkinter as ctk
from PIL import Image


class Vertical(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master,fg_color="#303030",corner_radius=7,width=155,height=800)

        #Image for the convo
        img_convo = ctk.CTkImage(light_image=Image.open("convoimage.png"),size=(16,16))

        #Button for convo
        self.conversation = ctk.CTkButton(self, text="Conversation",
                                          image=img_convo,
                                          compound="left",
                                          font=("Times New Roman", 16),
                                          text_color="white",
                                          fg_color="#303030",
                                          hover_color="#2B2B2B",
                                          height=40
                                         )
        self.conversation.place(x=7,y=265)

        # Image for Resources
        img_resources = ctk.CTkImage(light_image=Image.open("resources.png"),size=(16,16))
        # Button for Resources
        self.resources = ctk.CTkButton(self, text="Resources",
                                       font=("Times New Roman", 16),
                                       text_color="white",
                                       fg_color="#303030",
                                       hover_color="#2B2B2B",
                                       height=40,
                                       image=img_resources,
                                       compound="left"
                                      )
        self.resources.place(x=6, y=320)

        # Image for Mood Tracker
        img_mood = ctk.CTkImage(light_image=Image.open("emotion.png"),size=(16,16))

        # Mood Tracker Button
        self.moodtrack = ctk.CTkButton(self, text="Mood Tracker",
                                       font=("Times New Roman", 16),
                                       text_color="white",
                                       fg_color="#303030",
                                       hover_color="#2B2B2B",
                                       height=40,
                                       image=img_mood,
                                       compound="left"
                                       )
        self.moodtrack.place(x=9, y=375)

        # Seperators
        border1 = ctk.CTkCanvas(self, height=1, width=223, bg="white")
        border1.create_line(0, 100, 300, 100, fill="black")
        border1.place(x=1, y=470)

        border2 = ctk.CTkCanvas(self, height=1, width=223, bg="white")
        border2.create_line(0, 100, 300, 100)
        border2.place(x=1, y=548)

