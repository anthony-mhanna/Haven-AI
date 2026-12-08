#Importing tkinter libraries for widgets
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import threading


from tkinter import *
from PIL import Image, ImageTk
import sqlite3
from tkinter import messagebox
import pygame

#To initialize window
colour = "#D4DBDD"
pygame.mixer.init()
xi=50
yi=12

#Model installed for the AI




        


#Class Windows
class Create(Toplevel):
    def __init__(self):
        super().__init__()
        self.title("Create Account")
        self.geometry("600x400")
        self.resizable(False,False)
        
        create_mainlabel = Label(self,text="Create Account",font=("Times New Roman",25),bg=colour,relief="ridge",padx=400,bd=2)
        create_mainlabel.pack()
        
        grey_frame = Frame(self,bg= "#D4DBDD",relief= "flat",padx=127,pady=115,highlightbackground= "black",highlightthickness=1)
        grey_frame.place(x=174,y=100)
        prototype = Label(grey_frame,text="",bg= "#D4DBDD")
        prototype.pack()
        
        create_frame = Frame(self,bg= "white",relief= "flat",width=230,height=205,bd=2,highlightbackground= "black",highlightthickness=1)
        create_frame.place(x=192,y=124)
        
        #Inside label
        create_label = Label(create_frame,text="Create",font=("Times New Roman",20),fg= "black",bg= "white")
        create_label.place(x=66,y=2)
        
        #Username Input field
        username = Label(create_frame,text="Username :",font=("Times New Roman",10),bg= "white",relief= "flat")
        username.place(x=3,y=70)
        self.username_entry = Entry(create_frame,bg= "white",width=18,bd=1)
        self.username_entry.place(x=68,y=71)
        
        #Password Input field
        password = Label(create_frame,text="Password :",bg= "white",relief= "flat",font=("Times New Roman",10))
        password.place(x=3,y=100)
        self.password_entry = Entry(create_frame,width=18,bd=1,bg= "white")
        self.password_entry.place(x=68,y=101)
        
        confirm_password = Label(create_frame,text="Confirm password :",bg= "white",relief= "flat",font=("Times New Roman",10))
        confirm_password.place(x=0,y=130)
        self.cp_entry = Entry(create_frame,width=18,bd=1,bg= "white")
        self.cp_entry.place(x=109,y=132)
        
        
        
        create_button1 = Button(create_frame,text="Create Account",bg= "#D4DBDD",fg= "black",font=("Times New Roman",8),relief= "flat",pady=1,padx=1,highlightbackground= "black",highlightthickness=1,command= self.create_account)
        create_button1.place(x=64,y=163)
        
        
    def create_account(self):
        userget = self.username_entry.get()
        passwordget = self.password_entry.get()
        confirmget = self.cp_entry.get()
        if confirmget == passwordget:
            con = sqlite3.connect("clients_db.db")
            cursor = con.cursor()
        
            cursor.execute("INSERT INTO clients(Username,Password) VALUES(:Username,:Password)",
            {
                   'Username':self.username_entry.get(),
                   'Password':self.password_entry.get()
                   
            })
            
                
            
            con.commit()
            con.close()
        
            self.username_entry.delete(0,END)
            self.password_entry.delete(0,END)
            self.cp_entry.delete(0,END)
            successful_create = messagebox.showinfo(title="Account Created",message="Your account has been created now you can login")
            
            create_destroy()
            login_page()
        else:
            passworderror = messagebox.showerror(title="Invalid Password",message="Check that both passwords match.")
        
        
def login_page():
    global login_window
    login_window = Login()
    
def create_page():
    global create_window
    login_window.destroy()
    create_window = Create()

def create_destroy():
    create_window.destroy()
    
            
        
      

class Login(Toplevel):
    def __init__(self1):
        super().__init__()
        self1.title("Login")
        self1.geometry("600x400")
        self1.resizable(False,False)
        
        main = Label(self1,text="Login Page",font= ("Times New Roman",25),bg= "#D4DBDD",relief= "ridge",padx=400,bd=2)
        main.pack()
        
        grey_frame = Frame(self1,bg= "#D4DBDD",relief= "flat",padx=127,pady=115,highlightbackground= "black",highlightthickness=1)
        grey_frame.place(x=174,y=100)
        prototype = Label(grey_frame,text="",bg= "#D4DBDD")
        prototype.pack()
        
        login_frame = Frame(self1,bg= "white",relief= "flat",width=230,height=205,bd=2,highlightbackground= "black",highlightthickness=1)
        login_frame.place(x=192,y=124)
        
        title = Label(login_frame,text="Login",font=("Times New Roman",20),fg= "black",bg= "white")
        title.place(x=68,y=2)
        
        username = Label(login_frame,text="Username :",font=("Times New Roman",10),bg= "white",relief= "flat")
        username.place(x=3,y=70)
        self1.logusername_entry = Entry(login_frame,bg= "white",width=18,bd=1)
        self1.logusername_entry.place(x=68,y=70)
        
        password = Label(login_frame,text="Password :",bg= "white",relief= "flat",font=("Times New Roman",10))
        password.place(x=3,y=100)
        self1.logpassword_entry = Entry(login_frame,width=18,bd=1,bg= "white",show="*")
        self1.logpassword_entry.place(x=68,y=100)
        
        confirm = Button(login_frame,text="Confirm",bg= "#D4DBDD",fg= "black",font=("Times New Roman",10),relief= "flat",pady=1,padx=1,highlightbackground= "black",highlightthickness=1,command=self1.login_access)
        confirm.place(x=76,y=132)
        
        create_label = Label(login_frame,text="Dont have an account?",font=("Times New Roman",8),relief= "flat",bg="white")
        create_label.place(x=0,y=170)
        
        create_account = Button(login_frame,text="Create account",fg="blue",bg="white",relief="flat",pady=1,padx=1,font=("Times New Roman",8),command=create_page)
        create_account.place(x=116,y=168)
       
    
    def login_access(self1):
        
        con = sqlite3.connect("clients_db.db")
        cursor = con.cursor()
        
        cursor.execute("SELECT * FROM clients WHERE Username = :Username AND Password = :Password",
        {
           'Username':self1.logusername_entry.get(),
           'Password':self1.logpassword_entry.get()
           
        }
        
        
        
        )
        
        self1.logusername_entry.delete(0,END)
        self1.logpassword_entry.delete(0,END)
        
        user = cursor.fetchone()
        
        if user:
            returnmessage = messagebox.showinfo(title="Succesful",message="Login successful")
            self1.detailslabel.config(text=f"{self.logusername_entry.get()}")
            self1.logusername_entry.delete(0,END)
            self1.logpassword_entry.delete(0,END)
            
             
            
                
                 
        else:
            error = messagebox.showerror(title="Login Invalid",message="Username or password are invalid")
            
            
        
        
        con.commit()
        con.close()
        
    
            
            
            
            
            
        
        
        
        
    
   
        

    

    
class mainApp():
    def __init__(self2):
        
        base = Tk() 
        base.title("Mental Health AI")
        base.configure(bg = "white")
        base.geometry("800x800")
        mainLabel = Label(base,text="Haven AI",font = ("Times New Roman",25),fg="black",bg= "#D4DBDD",padx=800,bd=2,relief= "ridge")
        mainLabel.pack()
        
        #Frames
        Categories= Frame(base,bg= "white",bd=1,pady=300,padx=30,relief= "solid")
        Categories.place(x=0,y=42)

        user_frame = Frame(base,bg= "#D4DBDD",pady=1,padx=5,relief= "ridge")
        user_frame.place(x=2,y=3)

        create_frame = Frame(base,bg= "#D4DBDD",pady=1,padx=5,relief= "ridge")
        create_frame.place(x=40,y=3)

        settings_frame = Frame(base,bg= "#D4DBDD", pady=1,padx=5,relief= "ridge" )
        settings_frame.place(x=1234,y=4)
        
        user_frame = Frame(base,bg= "#D4DBDD",pady=1,padx=5,relief= "ridge")
        user_frame.place(x=2,y=3)


        #Categories
        Conversation = Button(Categories,text= "Conversation",font=("Times New Roman",12),bg="white",relief= "flat",command=self2.change_conversation)
        Conversation.pack()

        Resources = Button(Categories,text= "Resources",font=("Times New Roman",12),bg= "white", relief= "flat",command=self2.change_resources)
        Resources.place(x=0,y=45)

        Moodtrack = Button(Categories,text= "Mood Tracker",font=("Times New Roman",12),bg= "white",relief= "flat",command=self2.change_mood)
        Moodtrack.place(x=0,y=90)

        #Seperators
        border1= Canvas(base,height=1,width=150,bg= "black",relief= "flat")
        border1.create_line(0,100,300,100,fill= "black")
        border1.place(x=1,y=380)

        border2= Canvas(base,height=1,width=150,bg= "black",relief= "flat")
        border2.create_line(0,100,300,100)
        border2.place(x=1,y=426)
        
        #Category Functions and Display
        self2.page_1 = Frame(base,bg="white",width=1150,height=1000)
        self2.page_1.place(x=157,y=44)
        
        
        #Resources Code
        self2.page_2 = Frame(base,bg="white",width=1150,height=1000)
        self2.page_2.place(x=157,y=44)
        
        music_button = Button(self2.page_2,text="Music",font=("Times New Roman",18),bg="white",width=30,height=1,relief="solid",highlightbackground="black",highlightthickness=2,command=mp3player)
        music_button.place(x=300,y=150)
        
        journal_button = Button(self2.page_2,text="Journalism",font=("Times New Roman",18),bg="white",width=30,height=1,relief="solid",highlightbackground="black",highlightthickness=2)
        journal_button.place(x=300,y=225)
        
        #Mood category and list for the pages
        self2.page_3 = Frame(base,bg="white",width=1150,height=1000)
        self2.page_3.place(x=157,y=44)
       
        
        self2.pages = [self2.page_1,self2.page_2,self2.page_3]
       
        #Icon button
        img_user = ImageTk.PhotoImage(Image.open("UserIcon.png"))
        self2.user_button = Button(user_frame,pady=1,padx=20,bg= "#D4DBDD",image=img_user,relief= "flat",command=self2.user_details)
        self2.user_button.pack()
                
        img_create = ImageTk.PhotoImage(Image.open("plusoriginal.png"))
        accountcreate_button = Button(create_frame,pady=1,padx=20,bg= "#D4DBDD",image=img_create,relief= "flat",command = login_page)
        accountcreate_button.pack()

        img_settings = ImageTk.PhotoImage(Image.open("originalsettings.png"))
        settings_button = Button(settings_frame,pady=1,padx=20,bg= "#D4DBDD",image=img_settings,relief= "flat")
        settings_button.pack()
        
        #AI CODE
        self2.user_entry = Entry(self2.page_1,width=55,fg="black",relief="groove",font=("Times New Roman",14),bg="white")
        self2.user_entry.place(x=320,y=550)
        
        
        
        
        img_send = ImageTk.PhotoImage(Image.open("sendbutton.png"))
        self2.send_button = Button(self2.page_1,width=20,height=30,image=img_send,bg="white",relief="flat",command=self2.thread)
        self2.send_button.place(x=822,y=545)
        
        #Model installed for the AI
        model = OllamaLLM(model= "llama3:8b")
        
       #Template to be given for the AI to answer
        template = """
           You are an expert in giving advice and short motivational speeches concerning mental health
        
           Here is the question to answer : {question}
         
         """
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | model
        
        
        base.mainloop()
        
    def send_message(self2):
        global yi
        
        
        question = self2.user_entry.get()
            
        #For the AI to respond
        chat = Label(self2.page_1,text=">You " + question,font=("Times New Roman",12),fg="black",bg="white")
        chat.place(x=50,y=yi)
        
        result = chain.invoke({"question":question})
            
        response = Label(self2.page_1,text=">Jarvis " + result,font=("Times New Roman",12),fg="black",bg="white")
        response.place(x=50,y=yi+25)
        yi+=50
        
    def thread(self2):
        threading.Thread(target=self2.send_message).start()
        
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
        
    def toggle(self2):
        self2.details.destroy()
        self2.user_button.config(command=self2.user_details)
        
    def user_details(self2):
        self2.details = Frame(base,bg="white",width=100,height=100,padx=20,pady=10,relief="raised",highlightbackground=colour,highlightthickness=1)
        self2.details.place(x=3,y=45)
            
        detailslabel = Label(self2.details,text="",bg="white",pady=5,padx=40)
        detailslabel.place(x=-20,y=-10)
        
        self2.user_button.config(command=self2.toggle) 
        
        
              
img_play = ImageTk.PhotoImage(Image.open("playbutton.png"))
img_stop = ImageTk.PhotoImage(Image.open("StopBu.png"))



   
class mp3player():
    def __init__(self):
        self.root = Toplevel()
        self.root.title("Mp3 Player")
        self.root.geometry("500x300")
        self.root.resizable(False,False)
        self.root.config(bg="white")
        
        self.Songlist = Listbox(self.root,bg="black",fg=colour,width=50,height=13)
        self.Songlist.pack()
        self.Songlist.insert(0,"9 - Dean Blunt and Panda Bear")
        self.Songlist.insert(0,"What You Heard - Sonder")
        
        
        self.frame= Frame(self.root,width=1,height=1,bg="white",relief="flat")
        self.frame.place(x=215,y=225)
        
        self.play_button = Button(self.frame,image=img_play,bg="white",relief="flat",command=self.play_music)
        self.play_button.pack()
        
        self.stop_button = Button(self.root,image=img_stop,bg="white",relief="flat")
        self.stop_button.place(x=290,y=225)
        
        self.root.mainloop()
    
    def play_music(self):
        song = self.Songlist.get(ACTIVE)
        song = f"C:/Users/antho/OneDrive/Anthony files/Cs project/music/{song}.mp3"
        pygame.mixer.music.load(song)
        pygame.mixer.music.play(loops=0)
     
        
        
    
main_window = mainApp()     


        
    















