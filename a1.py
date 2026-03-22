from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

# Main Window
root = Tk()
root.title('Denomination Counter')
root.configure(bg='light blue')
root.geometry('650x400')

# Image
upload = Image.open("app_img.jpg")
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)

img_label = Label(root, image=image, bg='light blue')
img_label.place(x=180, y=20)

# Welcome text
label1 = Label(root,
    text="Hey User! Welcome to Denomination Counter Application.",
    bg='light blue')
label1.place(relx=0.5, y=340, anchor=CENTER)

# Function to open new window
def topwin():
    top = Toplevel(root)
    top.title("Currency Denomination Counter")
    top.configure(bg='grey')
    top.geometry('600x400')

    # Label
    label = Label(top, text="Enter Amount", bg='grey')
    label.place(x=230, y=50)

    # Entry
    entry = Entry(top)
    entry.place(x=200, y=80)

    # Result Labels
    l1 = Label(top, text="2000 Notes", bg='grey')
    l1.place(x=180, y=200)

    l2 = Label(top, text="500 Notes", bg='grey')
    l2.place(x=180, y=230)

    l3 = Label(top, text="100 Notes", bg='grey')
    l3.place(x=180, y=260)

    # Result values
    t1 = Label(top, text="", bg='grey')
    t1.place(x=270, y=200)

    t2 = Label(top, text="", bg='grey')
    t2.place(x=270, y=230)

    t3 = Label(top, text="", bg='grey')
    t3.place(x=270, y=260)

    # Function to calculate
    def calculate():
        amount = int(entry.get())

        note2000 = amount // 2000
        amount %= 2000

        note500 = amount // 500
        amount %= 500

        note100 = amount // 100

        t1.config(text=str(note2000))
        t2.config(text=str(note500))
        t3.config(text=str(note100))

    # Button
    btn = Button(top, text="Calculate", command=calculate)
    btn.place(x=240, y=120)

# Message box
def msg():
    messagebox.showinfo("Alert", "Let's calculate denomination!")
    topwin()

# Button
button1 = Button(root,
    text="Let's get started!",
    command=msg,
    bg='brown',
    fg='white')
button1.place(x=260, y=360)

root.mainloop()