import tkinter as tk
from PIL import Image, ImageTk
from plyer import notification
import time
from tkinter import messagebox

# Create main window
t = tk.Tk()
t.title("NOTIFICATION")
t.geometry("500x400")
img = Image.open("D:/images.png")
tkimage = ImageTk.PhotoImage(img)

#get details
def get_details():
    get_title=title.get()
    get_msg = msg.get()
    get_time = time1.get()
    if get_title == "" or get_msg == ""or get_time=="":
        messagebox.showerror("alert","all fields are req..!!")
    else:
        int_time=int(float(get_time))
        minToSec=int_time*60
        messagebox.showinfo("notification set","notfication set!!")
        t.destroy()
        time.sleep(minToSec)
        notification.notify(title=get_title,message=get_msg,app_name="notification", #app_icon="D:\ appicon.png",
                            timeout=10)


img_label = tk.Label(t, image=tkimage,width=200,height=200)
img_label.grid()

# Label 1
t_label = tk.Label(t, text="NOTIFY", font=("Arial", 15))
t_label.place(x=270, y=30)

# Entry 1
title = tk.Entry(t, width=25, font=("Arial", 10))
title.place(x=230, y=60)

# Label 2
m_label = tk.Label(t, text="display mess..", font=("Arial", 15))
m_label.place(x=300, y=120)
# Entry 2
msg = tk.Entry(t, width=30, font=("Arial", 10))
msg.place(x=260, y=150, height=70)

# Label 3
time_label = tk.Label(t, text="set time", font=("Arial", 15))
time_label.place(x=220, y=220)

# Entry 3
time1 = tk.Entry(t, width=5, font=("Arial", 20))
time1.place(x=350, y=240)

# Label 4
time_min_label = tk.Label(t, text="min:", font=("poppins", 15))
time_min_label.place(x=260, y=250)

#button
but=tk.Button(t,text="SET NOTIFICATION!",font=("poppins",10,'bold'),fg="#ffffff",bg="#528DFF",width=20,relief="raised",
            command=get_details)
but.place(x=50,y=270)


t.mainloop()





