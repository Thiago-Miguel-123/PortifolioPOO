# Imports da bibliotéca e da função de caixa de dialogo
import tkinter as tk
from tkinter import messagebox


# Obtém os textos digitados
def realizar_login():
    usuario = entrada_usuario.get().strip()
    senha = entrada_senha.get().strip()
    if usuario == "admin" and senha == "1234":     # Exemplo de verificação da senha e usuário
        messagebox.showinfo("Sucesso", "Login efetuado")
    else:
        messagebox.showerror(
            "Erro", "Usuário ou senha incorretos."
        )

#Cria a janela
janela = tk.Tk()
janela.title(" Tknter :D")
janela.geometry("500x500")
janela.resizable(False, False)


# Criação de texto
titulo_label = tk.Label( janela, text="Tela de Login", font=("Arial", 14, "bold"), fg="black" )
titulo_label.pack(pady=15) #Padding do texto


#campo do usuário
usuario_label = tk.Label( janela, text="Nome de Usuário:", font=("Arial", 10) )
usuario_label.pack(anchor="w", padx=40)  # Alinhado à esquerda
entrada_usuario = tk.Entry(janela, font=("Arial", 10), width=30) # campo de texto
entrada_usuario.pack(pady=5)

#Campo da senha
senha_label = tk.Label(janela, text="Senha:", font=("Arial", 10))
senha_label.pack(anchor="w", padx=40)

entrada_senha = tk.Entry(janela, font=("Arial", 10), width=30, show="*") #O show='*' oculta os caracteres digitados na senha
entrada_senha.pack(pady=5)

# Cria o botão de login, ele chama a função que foi criada lá atrás
botao_login = tk.Button( janela, text="Entrar", command=realizar_login, bg="#FFFF00", fg="black", font=("Arial", 10, "bold"), width=15, )
botao_login.pack(pady=15)

# Mantém a janela aberta escutando eventos de cliques, teclado e fechamento.
janela.mainloop()