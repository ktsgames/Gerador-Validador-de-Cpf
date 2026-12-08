import customtkinter as ctk
from validacao import validar, gerar
import pyperclip

app = ctk.CTk()
app.geometry("600x400")
app.configure(fg_color="#1E1E1E")


tela = ctk.CTkFrame(
    app,
    fg_color="#252525"
)
tela.pack(fill="both", expand=True, padx=20, pady=20)


def verificar():
    resultado = validar(entrada.get())

    if resultado == True:
       resposta.configure(text="CPF Valido!!")
    else:
        resposta.configure(text="CPF Invalido!!")
        

    


def gerador():

    resposta_gerador.configure(text=gerar())

def copiar():
    texto = resposta_gerador.cget("text")
    pyperclip.copy(texto)


titulo = ctk.CTkLabel(
    tela,
    text="Valida CPF",
    font=("Arial", 30),
    text_color="white"
)
entrada = ctk.CTkEntry(
    tela,
    width=300,
    height=40,
    placeholder_text="Digite seu nome",
    font=("Arial", 16),
    text_color="#FFFFFF",
    fg_color="#252525",
    border_color="#0078D4",
    corner_radius=10
)

botao = ctk.CTkButton(
    tela,
    text="Validar seu CPF",
    width=200,
    height=45,
    font=("Arial", 16, "bold"),
    fg_color="#0078D4",
    hover_color="#005A9E",
    corner_radius=10,
    command=verificar
)

botaoGera = ctk.CTkButton(
    tela,
    text="gerar CPF valido",
    width=200,
    height=45,
    font=("Arial", 16, "bold"),
    fg_color="#0078D4",
    hover_color="#005A9E",
    corner_radius=10,
    command = gerador
)

resposta = ctk.CTkLabel(
    tela,
    text="",
    font=("Arial", 20)
)

resposta_gerador = ctk.CTkLabel(
    tela,
    text="",
    font=("Arial", 18)
)

botao_copia = ctk.CTkButton(
    tela,
    text="Copiar",
    command= copiar
)

titulo.pack(pady=20)
entrada.pack(pady=10)
botao.pack(pady=8)
botaoGera.pack(pady=8)
resposta.pack(pady=5)
resposta_gerador.pack(pady=5)
botao_copia.pack(pady=3)


app.mainloop()

