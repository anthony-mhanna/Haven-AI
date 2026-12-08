import customtkinter as ctk
import threading
import requests
import json

# File Imports
from Horizontal import *
from Userdetail import Userframe
from Verticalbar import Vertical
from AIFrame import AIPage
from ResourcesFr import Toolframe
from musicplayer import MP3

# Model installed for the AI

yi = 50




class MAINApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Mental Health")
        self.geometry("1000x1000")
        self.resizable(False, False)

        mainlabel = ctk.CTkLabel(self, text="Haven AI", font=("Times New Roman", 25), fg="black", bg="#D4DBDD", padx=800, bd=2,
                          relief="ridge")
        mainlabel.pack()

        # Horizontal Bar
        self.userdetails = Userbutton(self)
        self.userdetails.place(x=2,y=5)

        self.settings_details= Settings(self)
        self.settings_details.place(x=967,y=5)

        self.login_button = Account(self)
        self.login_button.place(x=35,y=5)

        self.userdetails.user_button.configure(command=self.user_show)

        # Vertical Bar or Categories
        self.vertbar = Vertical(self)
        self.vertbar.place(x=0,y=43,width=130,height=800)

        #AI Frame
        self.vertbar.conversation.configure(command=self.show_convo)


        # Resources Frame
        self.vertbar.resources.configure(command=self.show_tool)



    # Methods
    def open_mp3(self):
        self.mp3 = MP3(self)

    def show_convo(self):
        self.AI_page = AIPage(self)
        self.AI_page.place(x=130, y=43, width=950, height=700)
        self.AI_page.send_button.configure(command=self.init_thread)

    def show_tool(self):
        self.tool_frame = Toolframe(self)
        self.tool_frame.place(x=130, y=43, width=950, height=700)
        self.tool_frame.music_button.configure(command=self.open_mp3)


    def user_show(self):
        global userframe
        self.userframe = Userframe(self)
        self.userframe.place(x=5,y=50,width=100,height=100)
        self.userdetails.user_button.configure(command=self.user_destroy)


    def user_destroy(self):
        self.userframe.destroy()
        self.userdetails.user_button.configure(command=self.user_show)

    # AI Methods
    def send_message(self):
        global yi
        global AI_response
        question = self.AI_page.user_entry.get()
        self.AI_page.userlabel = tk.Label(self, text=">YOU" + "  "+ question, font=("Times New Roman", 12), fg="black")
        self.AI_page.userlabel.place(x=135,y=yi)
        self.AI_page.user_entry.delete(0, tk.END)
        data = {
            "model": "qwen2.5:3b",
            "messages": [{
                "role":"system",
                "content":"You are a therapist speak like a human and never mention that you are an AI and only short responses and your name is Jarvis."
            },{
                "role": "user",
                "content": question
            }],
            "stream": False
        }
        url = "http://localhost:11434/api/chat"
        result = requests.post(url, json=data)
        json_response = json.loads(result.text)

        AI_response = json_response["message"]["content"]
        self.after(0,self.update)
        yi = yi + 65

    def update(self):
        global yi
        self.AI_page.AIlabel = tk.Label(self, text=">AI" + "  " + str(AI_response), font=("Times New Roman", 12), fg="black",
                                        anchor="nw",wraplength=830)
        self.AI_page.AIlabel.place(x=135, y=yi)
        yi = yi + 65

    def init_thread(self):
        self.thread = threading.Thread(target=self.send_message)
        self.thread.start()




if __name__ == "__main__":
    app = MAINApp()
    app.mainloop()









