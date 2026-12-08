from tkinter import *
from PIL import Image, ImageTk
import sqlite3
from tkinter import messagebox
import pygame


from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import threading


colour = "#D4DBDD"
pygame.mixer.init()

yi=12




class mainApp(Tk):
    def __init__(self2):
        super().__init__()
        self2.geometry("800x800")
        
        mainLabel = Label(self2,text="Haven AI",font = ("Times New Roman",25),fg="black",bg= "#D4DBDD",padx=800,bd=2,relief= "ridge")
        mainLabel.pack()
        
        #Frames
        Categories= Frame(self2,bg= "white",bd=1,pady=300,padx=30,relief= "solid")
        Categories.place(x=0,y=42)

        user_frame = Frame(self2,bg= "#D4DBDD",pady=1,padx=5,relief= "ridge")
        user_frame.place(x=2,y=3)

        create_frame = Frame(self2,bg= "#D4DBDD",pady=1,padx=5,relief= "ridge")
        create_frame.place(x=40,y=3)

        settings_frame = Frame(self2,bg= "#D4DBDD", pady=1,padx=5,relief= "ridge" )
        settings_frame.place(x=1234,y=4)
        
        user_frame = Frame(self2,bg= "#D4DBDD",pady=1,padx=5,relief= "ridge")
        user_frame.place(x=2,y=3)


        #Categories
        Conversation = Button(Categories,text= "Conversation",font=("Times New Roman",12),bg="white",relief= "flat",command=self2.change_conversation)
        Conversation.pack()

        Resources = Button(Categories,text= "Resources",font=("Times New Roman",12),bg= "white", relief= "flat",command=self2.change_resources)
        Resources.place(x=0,y=45)

        Moodtrack = Button(Categories,text= "Mood Tracker",font=("Times New Roman",12),bg= "white",relief= "flat",command=self2.change_mood)
        Moodtrack.place(x=0,y=90)

        #Seperators
        border1= Canvas(self2,height=1,width=150,bg= "black",relief= "flat")
        border1.create_line(0,100,300,100,fill= "black")
        border1.place(x=1,y=380)

        border2= Canvas(self2,height=1,width=150,bg= "black",relief= "flat")
        border2.create_line(0,100,300,100)
        border2.place(x=1,y=426)
        
        #Category Functions and Display
        self2.page_1 = Frame(self2,bg="white",width=1150,height=1000)
        self2.page_1.place(x=157,y=44)
        
        
        #Resources Code
        self2.page_2 = Frame(self2,bg="white",width=1150,height=1000)
        self2.page_2.place(x=157,y=44)
        
        music_button = Button(self2.page_2,text="Music",font=("Times New Roman",18),bg="white",width=30,height=1,relief="solid",highlightbackground="black",highlightthickness=2)
        music_button.place(x=300,y=150)
        
        journal_button = Button(self2.page_2,text="Journalism",font=("Times New Roman",18),bg="white",width=30,height=1,relief="solid",highlightbackground="black",highlightthickness=2)
        journal_button.place(x=300,y=225)
        
        
        self2.page_3 = Frame(self2,bg="white",width=1150,height=1000)
        self2.page_3.place(x=157,y=44)
       
        
        self2.pages = [self2.page_1,self2.page_2,self2.page_3]
       
        #Icon button
        img_user = ImageTk.PhotoImage(Image.open("UserIcon.png"))
        user_button = Button(user_frame,pady=1,padx=20,bg= "#D4DBDD",image=img_user,relief= "flat")
        user_button.image = img_user
        user_button.pack()
                
        img_create = ImageTk.PhotoImage(Image.open("plusoriginal.png"))
        accountcreate_button = Button(create_frame,pady=1,padx=20,bg= "#D4DBDD",image=img_create,relief= "flat")
        accountcreate_button.image = img_create
        accountcreate_button.pack()

        img_settings = ImageTk.PhotoImage(Image.open("originalsettings.png"))
        settings_button = Button(settings_frame,pady=1,padx=20,bg= "#D4DBDD",image=img_settings,relief= "flat")
        settings_button.image = img_settings
        settings_button.pack()
        
        
        
        self2.user_entry = Entry(self2.page_1,width=55,fg="black",relief="groove",font=("Times New Roman",14),bg="white")
        self2.user_entry.place(x=320,y=550)
        
        img_send = ImageTk.PhotoImage(Image.open("sendbutton.png"))
        self2.send_button = Button(self2.page_1,width=20,height=30,image=img_send,bg="white",relief="flat",command=self2.send_message)
        self2.send_button.image = img_send
        self2.send_button.place(x=822,y=545)
        
        #Model installed for the AI
        model = OllamaLLM(model= "llama3:8b")
        
        #Template to be given for the AI to answer
        template = """
           You are an expert in giving advice and short motivational speeches concerning mental health
        
           Here is the question to answer : {question}
         
         """
        prompt = ChatPromptTemplate.from_template(template)
        self2.chain = prompt | model
        
      
    def send_message(self2):
        
        question = self2.user_entry.get()
            
        #For the AI to respond
        chat = Label(self2.page_1,text=">You " + question,font=("Times New Roman",12),fg="black",bg="white")
        chat.place(x=50,y=yi)
        
        self2.result = self2.chain.invoke({"question":question})
            
        
        
        self2.after(0,self2.update_content)
        
    def update_content(self2):
        global yi
        response = Label(self2.page_1,text=">Jarvis " + self2.result,font=("Times New Roman",12),fg="black",bg="white")
        response.place(x=50,y=yi+25)
        yi+=50
        


        
    def change_resources(self2):
        self2.pages[0].place_forget()
        self2.pages[2].place_forget()
        self2.pages[1].place(x=157,y=44)
        
    def change_conversation(self2):
        self2.pages[1].place_forget()
        self2.pages[2].place_forget()
        self2.pages[0].place(x=157,y=44)
        
    def change_mood(self2):
        self2.pages[0].place_forget()
        self2.pages[1].place_forget()
        self2.pages[2].place(x=157,y=44)
        
        
          
          
          
          
if __name__ == "__main__":
    main = mainApp()
    main.mainloop()
    
   
