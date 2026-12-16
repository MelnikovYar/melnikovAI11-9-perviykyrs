import tkinter as tk

window = tk.Tk()
window.config(background='#19224e')
window.title('ai club')
window.geometry('800x600')


title = tk.Label(window, text='AI CLUB',
                 foreground='lightblue',
                 font=('Arial', 35, 'bold'),
                 background='#19224e'
)
title.pack()



a = tk.Label(window, text='Анкета участника',
             background='#19224e',
             font=('Arial', 15),
             foreground='white'
)
a.pack()

name = tk.Label(window, text='Ваше имя',
             background='#19224e',
             font=('Arial', 15),
             foreground='white',
             pady=15
)
name.pack()

nameinput = tk.Entry(window, font=('Arial', 15), width=30,
                     background='#573658', foreground='white')
nameinput.pack()

age = tk.Label(window, text='Ваш возраст',
             background='#19224e',
             font=('Arial', 15),
             foreground='white',
             pady=15
)
age.pack()

ageinput = tk.Entry(window, font=('Arial', 15), width=30,
                     background='#573658', foreground='white')
ageinput.pack()

ai = tk.Label(window, text='Интересующая область ИИ',
             background='#19224e',
             font=('Arial', 15),
             foreground='white',
             pady=15
)
ai.pack()

aiinput = tk.Entry(window, font=('Arial', 15), width=30,
                     background='#573658', foreground='white')
aiinput.pack()

msg = tk.Label(window, text='Заполните анкету и нажмите на кнопку',
               background='#242024',
               font=('Arial', 16),
               foreground='#7462a0',
               padx=10,
               pady=15
)
msg.pack(pady=30)


def sendmsg():

    nameget = nameinput.get()
    ageget = ageinput.get()
    aiget = aiinput.get()
    if nameget == '':
        msg.config(text='Заполните все поля!')
    elif ageget == '':
        msg.config(text='Заполните все поля!')
    elif aiget == '':
        msg.config(text='Заполните все поля!')

    if name != '' and age != '' and ai != '':
        msg.config(text=f'Ваша анкета принята на рассмотрение \n Имя: {nameget}\n Возраст: {ageget}\n Интересующая область ИИ: {aiget}',
                        fg='#833968'
)
         
b1 = tk.Button(window, text='Отправить Анкету',
                    font=('Arial', 20, 'bold'),
                    foreground='darkred',
                    background='violet',
                    command=sendmsg)
b1.pack()


def clear():
    ageinput.delete(0, tk.END)
    nameinput.delete(0, tk.END)
    aiinput.delete(0, tk.END)

b2 = tk.Button(window, text='очистить поля',
               font=('Arial', 16),
               command=clear
)
b2.pack()

window.mainloop()