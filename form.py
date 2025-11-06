import tkinter as tk

root = tk.Tk()

root.title("Gabriel")
root.geometry("1000x500")

nome_label = tk.Label(root, text="Digite seu Nome")
nome_label.grid(row=0,column=0,padx=5,pady=5, sticky="n")


nome_entry = tk.Entry(root)
nome_entry.grid(row=0,column=1,padx=5,pady=5)


email_label = tk.Label(root, text="Email:")
email_label.grid(row=1,column=0,padx=5,pady=5 ,sticky="n")

email_entry = tk.Entry(root)
email_entry.grid(row=1,column=1,padx=5,pady=5)

idade_label = tk.Label(root, text="idade")
idade_label.grid(row=2,column=0,padx=5,pady=5, sticky="n")

email_entry = tk.Entry(root)
email_entry.grid(row=2,column=1,padx=5,pady=5)

botao=tk.Button(root,text="enviar")
botao.grid(row=3,column=0, columnspan=2,padx=20,pady=10)

root.mainloop()

