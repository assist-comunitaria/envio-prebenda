import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
import json
import __main__

caminho_do_arquivo = ""


def escolher_arquivo():
    global caminho_do_arquivo
    caminho_do_arquivo = filedialog.askopenfilename(
        title="Selecione o arquivo JSON",
        filetypes=(("Arquivos JSON", "*.json"), ("Todos os arquivos", "*.*"))
    )
    if caminho_do_arquivo:
        label_status.config(text=f"Arquivo selecionado: {caminho_do_arquivo}")


def iniciar_automacao():
    """Lê o arquivo JSON e inicia o processo de automação."""
    if not caminho_do_arquivo:
        messagebox.showerror("Erro", "Por favor, selecione um arquivo JSON primeiro.")
        return

    try:
        with open(caminho_do_arquivo, 'r', encoding='utf-8') as arquivo:
            dict_files = json.load(arquivo)

        messagebox.showinfo("Iniciando", "O processo de automação será iniciado.")

        __main__.all_automation()
        print("Iniciando automação com o seguinte dicionário:")
        print(dict_files)

    except FileNotFoundError:
        messagebox.showerror("Erro", "O arquivo não foi encontrado.")
    except json.JSONDecodeError:
        messagebox.showerror("Erro", "O arquivo JSON está mal formatado.")
    except Exception as e:
        messagebox.showerror("Erro de Automação", f"Ocorreu um erro durante a automação: {e}")


# --- Configuração da interface ---
janela = tk.Tk()
janela.title("Ferramenta de Automação")
janela.geometry("500x200")

label_status = tk.Label(janela, text="Nenhum arquivo selecionado.", wraplength=450)
label_status.pack(pady=10)

btn_selecionar = tk.Button(janela, text="Selecionar Arquivo JSON", command=escolher_arquivo)
btn_selecionar.pack(pady=5)

# Botão para iniciar a automação
btn_iniciar = tk.Button(janela, text="Iniciar Automação", command=iniciar_automacao)
btn_iniciar.pack(pady=5)

# Inicia o loop da interface
janela.mainloop()