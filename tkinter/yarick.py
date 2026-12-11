import tkinter as tk
import random


colors = ['green', 'red', 'blue', 'cyan', 'indian red', 'yellow', 'orange', 'black', 'white', 'darkred', 'darkblue', 'lightblue']

def click():
    print('Нажатие')
    l1.config(text='Кнопка нажата!')


def reset():
    print('Сброс балласта произведен успешно!!')
    l1.config(text='Нажми на кнопку что бы начать')


def rand():
    c = random.choice(colors)
    n = random.randint(1,100)
    window.config(background=c)
    l1.config(text=n)
    print(f'Выбрано число {n} и цвет {c}')




window = tk.Tk()
window.title("random project")
window.geometry("800x600")
window.configure(background='black')
window.resizable(width=False,height=False)

l1 = tk.Label(window, text='Нажми на кнопку что бы начать',
              font=('Arial', 26),
              foreground='white',
              background='black'

)       
l1.pack()


button = tk.Button(window, text='Нажать',
                   font=("Arial", 14),
                   command=click
)
button.pack()



reset = tk.Button(window, text='Сброс',
                  command=reset,
                  font=("Arial", 14)
)
reset.pack()



randomizer = tk.Button(window, text='Рандомайзер',
                       command=rand,
                       font=('Arial', 26)
)
randomizer.pack()
window.mainloop()
