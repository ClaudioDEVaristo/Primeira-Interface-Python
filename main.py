import customtkinter as ctk

ctk.set_appearance_mode('dark')

# Criar função de funcionalidade do botão
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    #verificar se o usuário é @DEVaristo e a senha OpyTaON
    if usuario == '@DEVaristo' and senha == 'OpyTaON':
        resulatdo_login.configure(text=('Login feito com sucesso'), 
        text_color = 'green')
    else:
        resulatdo_login.configure(text=('Falha ao efetuar o login'), 
        text_color = 'red')

# Criação da janlea principal
app = ctk.CTk()  # Nome da minha palicação
app.title('Sistema de login')
app.geometry('300x300')

# Criação dos campos
# Label
Label_usuario = ctk.CTkLabel(app, text='Usuário:')
Label_usuario.pack(pady=10)
# Entry
campo_usuario = ctk.CTkEntry(app, placeholder_text=('Digite seu usuário'))
campo_usuario.pack(pady=10)
# Label
Label_senha = ctk.CTkLabel(app, text='Senha:')
Label_senha.pack(pady=10)
# Entry
campo_senha = ctk.CTkEntry(app, placeholder_text=('Digite sua senha'))
campo_senha.pack(pady=10)
# Button
botao_login = ctk.CTkButton(app, text='Login', command=validar_login)
botao_login.pack(pady=10)
# Campo Feedback de login
resulatdo_login = ctk.CTkLabel(app, text=(''))
resulatdo_login.pack(pady=10)

# Iniciar a aplicação
app.mainloop()
