import tkinter as tk

window = tk.Tk()
window.title('KONG')
window.minsize(width=600, height=600)

title_label = tk.Label(master=window, text='วันว่างๆของเด็กนิติศาสตร์ท่านหนึ่ง มันขยายตัวหนังสือไงวะ')
title_label.pack(pady=300)


window.mainloop()