import anthropic
import customtkinter as ctk
import threading


class Main(ctk.CTk):
    def __init__(self, **kwargs):
        super().__init__()
        self.geometry("1000x1000")
        main = ctk.CTkLabel(self,text="Test",
                            text_color="black",
                            fg_color="grey")
        main.pack()

        self.label = ctk.CTkLabel(self,text="",fg_color="black",text_color="white",width=500)
        self.label.pack()

        self.button = ctk.CTkButton(self,text="Initiate",command=self.init_thread)
        self.button.pack()


    def send_message(self):
        count = True

        client = anthropic.Anthropic(
            base_url='http://localhost:11434',
            api_key='ollama',
        )

        while count == True:

            with client.messages.stream(
                    model='qwen2.5:3b',
                    max_tokens=1024,
                    messages=[{'role': 'user', 'content': 'How are you?'}]
            ) as stream:
                output = " "
                for text in stream.text_stream:
                    output = output + text
                    self.label.configure(text=output)
                count = False


    def init_thread(self):
        self.thread = threading.Thread(target=self.send_message)
        self.thread.start()





# Old way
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



if __name__ =="__main__":
    window=Main()
    window.mainloop()




