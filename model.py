import tkinter as tk
from tkinter import ttk
from sklearn.feature_extraction.text import CountVectorizer
#Para classificação de texto.
from sklearn.naive_bayes import MultinomialNB
#Ajuda a criar pipelines de aprendizado de máquina
from sklearn.pipeline import make_pipeline
#Fornece uma maneira de interagrr com o sistema operacional
import os

#Carrega as palavras e rotulos
def carrregar_dados():
    palavras = []
    rotulos = []
#Verfica se o arquivo de dados existe no caminho expecificado usando o path
    if os.path.exists('Caminho que esta o documento\\palavras.txt'):
#Abre o arquivo em modo leitura
        with open('caminho que esta o documento\\palavras.txt', 'r') as f:
#Ler as linhas do arquivo 
            for linha in f:
                try:
#remove espaços em branco e quebras de linha com strip
                    palavra, rotulo = linha.strip().split(',')
#Adiciona a palabra e o rotulo ás listas corrresondentes
                    palavras.append(palavra)
                    rotulos.append(int(rotulo)) #Converte o rotulo para um inteiro
                except ValueError:
                    print(f"Erro ao processar a linha: {linha.strip()}")

        return palavras, rotulos
    

def salvar_dados(palavras, rotulos):
    with open('caminho que esta o documento\\palavras.txt', 'w') as f:
        for palavra, rotulo in zip(palavras,rotulos):
            f.write(f"{palavra}, {rotulo}\n")



def treinar_modelo(palavras,rotulos):

#Pipeline de machine learning utilizando a função make_pipeline
# ->CountVectorizer para transformar as palavras em vetores numéricos ->MultinominaLnb para aplicar o algoritmo de classificação NaiveBayes.
    modelo = make_pipeline(CountVectorizer(), MultinomialNB())

    modelo.fit(palavras,rotulos)

    return modelo


#Inicializar palavras e rótulos chamando a função carregar_dados;
palavras, rotulos = carrregar_dados()

if palavras and rotulos:
    modelo = treinar_modelo(palavras,rotulos)
else:
    print("O conjunto de treinamento está vazio. Adicione algumas palavras e rótulos")



def adicionar_palavra():
    global modelo
    global palavras, rotulos

    nova_palavra = entrada_palavra.get()
    novo_rotulo = var_rotulo.get()

    if nova_palavra and (novo_rotulo == 0 or novo_rotulo == 1):

        if nova_palavra not in palavras:

            palavras.append(nova_palavra.lower())
            rotulos.append(novo_rotulo)

            salvar_dados(palavras, rotulos)

            modelo = treinar_modelo(palavras, rotulos)

            lbl_resultado['text'] = f"A palavra '{nova_palavra}' foi adicionada"
        else:
            lbl_resultado['text'] = f"A palavra '{nova_palavra}' já está no conjunto de treinamento. "



def verificar_palavra():
#Declarar modelos como variáveis globais para ter acesso dentro da função
    global modelo
    global palavras, rotulos

#Recarregar os dados e retreinar o modelo
    palavras, rotulos = carrregar_dados()
    modelo = treinar_modelo(palavras,rotulos)

#Reber a palavra adicionada na caixa de palavra pelo usuário convertendo para minúscula
    consulta_palavra = entrada_palavra.get().lower()

    if consulta_palavra in palavras:
        previsao = modelo.predict ([consulta_palavra])
        lbl_resultado['text'] = f"Previsão para '{consulta_palavra}': {'é uma fruta' if previsao[0] == 1 else 'Não é uma fruta'}"
    else:
        lbl_resultado['text'] = f"A palavra '{consulta_palavra}' não está no conjunto de treinamento. Por favor, adicione-a"







janela = tk.Tk()

janela.geometry("900x300")
janela.title("Classificador de frutas")

fonte_titulo = ("Arial", 24)
fonte_texto = ("Arial",16)
cor_fundo = "#f2f2f2"
cor_botao = "#4caf50"
cor_texto_botao = "#ffffff"

janela.configure(bg=cor_fundo)

lbl_instrucao = tk.Label(janela,
                         text = "Insira uma palavra:",
                         font = fonte_titulo, bg = cor_fundo)

lbl_instrucao.grid(row=0, column=0, padx=20, pady=20)

entrada_palavra = tk.Entry(janela,
                           font=fonte_texto)
entrada_palavra.grid(row=0, column=1,padx=20,pady=20)

var_rotulo = tk.IntVar()
var_rotulo.set(0)

r1 = tk.Radiobutton(janela,
                    text = "Não é uma fruta",
                    variable=var_rotulo,
                    value=0,
                    font=fonte_texto,
                    bg= cor_fundo)
r1.grid(row=1, column=0,padx=20,pady=10)


r2 = tk.Radiobutton(janela,
                    text="É uma fruta",
                    variable=var_rotulo,
                    value=1,
                    font=fonte_texto,
                    bg=cor_fundo)
r2.grid(row=1,column=1,padx=20,pady=10)

btn_adicionar = tk.Button(janela,
                          text= "Adicionar Palavra",
                          command=adicionar_palavra,
                          font=fonte_texto,
                          bg= cor_botao,
                          fg=cor_texto_botao)

btn_adicionar.grid(row=2,column=0,padx=20,pady=20)

btn_verificar = tk.Button(janela,
                          text="Verificar Palavra",
                          command=verificar_palavra,
                          bg=cor_botao,
                          fg=cor_texto_botao,
                          font=fonte_texto)
btn_verificar.grid(row=2, column=1, padx=20, pady=20)

lbl_resultado = tk.Label(janela,
                         text="Resultado",
                         font=("Arial,20"),
                         bg=cor_fundo)
lbl_resultado.grid(row=3,columnspan=2,padx=20,pady=20)




janela.mainloop()


