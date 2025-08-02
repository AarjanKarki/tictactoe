from tkinter import *
window=Tk()
window.geometry('600x450')
class tictactoe():
    def __init__(self,window):
        self.window=window
        self.window.title('tictactoe')
        self.buttons=[]
        self.currentplayer='x'
    def creatingbutton(self):
        for i in range(0,9):
            btn=Button(self.window,width=200,height=150,text='Aarjan')
            btn.grid(row=i//3,column=i%3)
            self.buttons.append(btn)




window.mainloop