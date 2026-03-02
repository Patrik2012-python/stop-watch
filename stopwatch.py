from tkinter import *
from tkinter import messagebox
import time

#this will create output window
window = Tk()

#a title for the window
window.title('stop watch')
#window size
window.geometry('600x600')
#bg color
window.configure(bg='white')

hour=StringVar()
minute=StringVar()
second=StringVar()
hour.set('00')
minute.set('00')
second.set('00')


def start():
    global hour
    global minute
    global second

    time_seconds= int(hour.get())*3600+int(minute.get())*60+int(second.get())
    while time_seconds >-1:
        mins, seconds = divmod(time_seconds, 60)
        hours= 00
        if mins > 60:
            hours, mins = divmod(minute, 60)
        hour.set(hours)
        minute.set(mins)
        second.set(seconds)
        window.update()
        time.sleep(1)
        if time_seconds== 0:
            messagebox.showinfo('countdown ended','time is up')
        time_seconds-=1

def stop():
    hour.set('00')
    minute.set('00')
    second.set('00')
    messagebox.showinfo('countdown ended','time is up')
    exit()
    

    



body= Label(window,width=10,bg='sky blue',font=('Ariel',60))
body.place(x=65,y=150)


hour_entrybox= Entry(window,width=12,font=('Ariel',12),textvariable=hour)
hour_entrybox.place(x=110,y=160)

minute_entrybox= Entry(window,width=12,font=('Ariel',12),textvariable=minute)
minute_entrybox.place(x=240,y=160)


second_entrybox= Entry(window,width=12,font=('Ariel',12),textvariable=second)
second_entrybox.place(x=370,y=160)





start_button= Button(window,text='Start',font=('Ariel',20),command= start)
start_button.place(x=270,y=300)

stop_button= Button(window,text='Stop',font=('Ariel',20),command= stop)
stop_button.place(x=360,y=300)





window.mainloop()
