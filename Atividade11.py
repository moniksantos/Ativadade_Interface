import customtkinter as ctk

from datetime import datetime
 
 
class SistemaBiblioteca:

    def __init__(self):

        ctk.set_appearance_mode("light")

        ctk.set_default_color_theme("blue")
 
        self.janela = ctk.CTk()

        self.janela.title("Sistema de Biblioteca")

        self.janela.geometry("630x600")

        self.janela.resizable(False, False)
        
        self.leitores = {}
        
 
        # Frame principal

        self.frame_principal = ctk.CTkFrame(self.janela)

        self.frame_principal.pack(padx=10, pady=10, fill="both", expand=True)
 
        # Cria 3 colunas

        self.frame_leitor = ctk.CTkFrame(self.frame_principal)

        self.frame_emprestimo = ctk.CTkFrame(self.frame_principal)

        self.frame_livro = ctk.CTkFrame(self.frame_principal)
 
        self.frame_leitor.grid(row=0, column=0, padx=10, pady=10, sticky="n")

        self.frame_emprestimo.grid(row=0, column=1, padx=10, pady=10, sticky="n")

        self.frame_livro.grid(row=0, column=2, padx=10, pady=10, sticky="n")
 
        # Cria seções

        self.criar_secao_leitor()

        self.criar_secao_emprestimo()

        self.criar_secao_livro()
 
        # Área inferior de respostas

        self.frame_resposta = ctk.CTkFrame(self.janela, height=120, corner_radius=10)

        self.frame_resposta.pack(fill="x", padx=10, pady=10)

        self.caixa_resposta = ctk.CTkTextbox(self.frame_resposta, height=100)

        self.caixa_resposta.pack(fill="both", expand=True, padx=10, pady=5)
 
        self.janela.mainloop()
 
    # ----------------- Seção Leitor -----------------

    def criar_secao_leitor(self):

        titulo = ctk.CTkLabel(self.frame_leitor, text="Leitor", font=("Arial", 16, "bold"), fg_color="purple", corner_radius=8, width=150)

        titulo.pack(pady=5)
 
        self.entry_id_leitor = ctk.CTkEntry(self.frame_leitor, placeholder_text="ID", width=180)

        self.entry_nome = ctk.CTkEntry(self.frame_leitor, placeholder_text="Nome", width=180)

        self.entry_tel = ctk.CTkEntry(self.frame_leitor, placeholder_text="Telefone", width=180)
 
        for e in [self.entry_id_leitor, self.entry_nome, self.entry_tel]:

            e.pack(pady=5)
 
        botoes = [

            ("Cadastrar", self.cadastrar_leitor),

            ("Atualizar", self.atualizar_leitor),

            ("Deletar", self.deletar_leitor),

            ("Consultar", self.consultar_leitor)

        ]
 
        for texto, comando in botoes:

            btn = ctk.CTkButton(self.frame_leitor, text=texto, fg_color="purple", width=150, command=comando)

            btn.pack(pady=3)
 
    # ----------------- Seção Empréstimo -----------------

    def criar_secao_emprestimo(self):

        titulo = ctk.CTkLabel(self.frame_emprestimo, text="Empréstimo", font=("Arial", 16, "bold"), fg_color="purple", corner_radius=8, width=150)

        titulo.pack(pady=5)
 
        self.entry_id_emp = ctk.CTkEntry(self.frame_emprestimo, placeholder_text="ID", width=180)

        self.entry_isbn_emp = ctk.CTkEntry(self.frame_emprestimo, placeholder_text="ISBN Livro", width=180)

        self.entry_data_dev = ctk.CTkEntry(self.frame_emprestimo, placeholder_text="Data devolução", width=180)

        self.entry_data_emp = ctk.CTkEntry(self.frame_emprestimo, placeholder_text="Data empréstimo", width=180)
 
        for e in [self.entry_id_emp, self.entry_isbn_emp, self.entry_data_dev, self.entry_data_emp]:

            e.pack(pady=5)
 
        botoes = [

            ("Empréstimo", self.realizar_emprestimo),

            ("Devolução", self.realizar_devolucao)

        ]

        for texto, comando in botoes:

            btn = ctk.CTkButton(self.frame_emprestimo, text=texto, fg_color="purple", width=150, command=comando)

            btn.pack(pady=3)
 
    # ----------------- Seção Livro -----------------

    def criar_secao_livro(self):

        titulo = ctk.CTkLabel(self.frame_livro, text="Livro", font=("Arial", 16, "bold"), fg_color="purple", corner_radius=8, width=150)

        titulo.pack(pady=5)
 
        self.entry_isbn = ctk.CTkEntry(self.frame_livro, placeholder_text="ISBN", width=180)

        self.entry_titulo = ctk.CTkEntry(self.frame_livro, placeholder_text="Título", width=180)

        self.entry_autores = ctk.CTkEntry(self.frame_livro, placeholder_text="Autores", width=180)

        self.entry_edicao = ctk.CTkEntry(self.frame_livro, placeholder_text="Edição", width=180)

        self.entry_qtd = ctk.CTkEntry(self.frame_livro, placeholder_text="Qtd. Exemplares", width=180)
 
        for e in [self.entry_isbn, self.entry_titulo, self.entry_autores, self.entry_edicao, self.entry_qtd]:

            e.pack(pady=5)
 
        botoes = [

            ("Cadastrar", self.cadastrar_livro),

            ("Atualizar", self.atualizar_livro),

            ("Deletar", self.deletar_livro),

            ("Consultar", self.consultar_livro),

            ("Disponibilidade", self.verificar_disponibilidade)

        ]
 
        for texto, comando in botoes:

            btn = ctk.CTkButton(self.frame_livro, text=texto, fg_color="purple", width=150, command=comando)

            btn.pack(pady=3)
 
    # ----------------- Funções de Log -----------------

    def registrar_mensagem(self, texto):

        hora = datetime.now().strftime("%H:%M:%S")

        self.caixa_resposta.insert("end", f"[{hora}] {texto}\n")

        self.caixa_resposta.see("end")
 
    # ----------------- Funções simuladas -----------------

    def cadastrar_leitor(self): 
        id_leitor = self.entry_id_leitor.get().strip()

        if id_leitor in self.leitores: #verifica se os leitores já existe  # se id_leitor existe em self.leitores print a mensagem no log self.registrar_mensagem 
            self.registrar_mensagem(f"Erro: Leitor com ID {id_leitor} já existe.")
            return
        if not self.entry_nome.get().strip() or not self.entry_tel.get().strip() or not id_leitor:#Verifica se os campos obrigatórios estão preenchidos se não estiverem preenchidos não deve cadastrar
            self.registrar_mensagem(f"Erro: Verifica os campos obrigatórios.")
            return
        
        self.leitores[id_leitor] = {
            "nome": self.entry_nome.get().strip(),
            "telefone": self.entry_tel.get().strip()
        }
        self.registrar_mensagem(f"Leitor cadastrado com sucesso!ID={self.entry_id_leitor.get().strip()},Nome= {self.entry_nome.get().strip()},Telefone={self.entry_tel.get().strip()} ") #função strip remover espaços em branco

        self.entry_id_leitor.delete(0, "end")
        self.entry_nome.delete(0, "end")
        self.entry_tel.delete(0, "end")

    def atualizar_leitor(self): self.registrar_mensagem("Leitor atualizado!")
        id_leitor = self.entry_id_leitor.get().strip()
        nome = self.entry _nome.get().strip()
        tel= self.entry_tel.get().strip()
    if id_leitor not in self.leitores:
        self.registrar_mensagem(f"Erro: Leitor com ID {id_leitor} não encontrado.")
        return
    if not id_leitor:
         def deletar_leitor(self): self.registrar_mensagem("Leitor deletado!")

    def consultar_leitor(self): self.registrar_mensagem("Consulta de leitor realizada.")

    def realizar_emprestimo(self):
        data_atual = datetime.now().strftime("%d/%m/%Y ")
        self.entry_data_emp.delete(0, "end")
        self.entry_data_emp.insert(0, data_atual)
        self.registrar_mensagem(f"Empréstimo realizado! Empréstimo: {data_atual}")

    def realizar_devolucao(self):
        data_atual = datetime.now().strftime("%d/%m/%Y")
        self.entry_data_emp.delete(0, "end")
        self.entry_data_emp.insert(0, data_atual)
        self.registrar_mensagem(f"Devolução realizada! Devolução: {data_atual}")

    def cadastrar_livro(self): self.registrar_mensagem("Livro cadastrado!")

    def atualizar_livro(self): self.registrar_mensagem("Livro atualizado!")

    def deletar_livro(self): self.registrar_mensagem("Livro deletado!")

    def consultar_livro(self): self.registrar_mensagem("Consulta de livro realizada.")

    def verificar_disponibilidade(self): self.registrar_mensagem("Livro disponível para empréstimo.")


if __name__ == "__main__":

    SistemaBiblioteca()

 