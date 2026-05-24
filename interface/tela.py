import csv
import os
import random
import time
from datetime import datetime
from tkinter import filedialog, messagebox

# CustomTkinter e Matplotlib
import customtkinter as ctk
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from reportlab.pdfgen import canvas

# Garante estabilidade do Matplotlib com o ciclo de renderização do Tkinter
matplotlib.use("TkAgg")

ctk.set_appearance_mode("Dark")  # Força o modo escuro inicial, mas aceita alternância total
ctk.set_default_color_theme("blue")


# ─── MOTOR DE CÁLCULO 
def calcular_emergia(quantidade: float, transformidade: float) -> float:
    if quantidade < 0 or transformidade < 0:
        raise ValueError("Quantidade e Transformidade não podem ser negativas.")
    return quantidade * transformidade


# ─── INTERFACE GRÁFICA PROFISSIONAL (GUI) ────────────────────────────────────
class AppEmergia(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.arquivo_csv = "dados/exemplo.csv"
        self.dados_emergia = []

        # Configurações de Janela
        self.title("SCALE - Sistema Inteligente de Emergia")
        self.geometry("1300x850")
        self.minsize(1200, 780)

        # ─── BARRA LATERAL DE NAVEGAÇÃO BRANDING ────────────────────────────
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=("#1f2937", "#1a1c23"))
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.logo_label = ctk.CTkLabel(
            self.sidebar, text="🌎 SCALE", font=ctk.CTkFont(size=28, weight="bold", family="Segoe UI")
        )
        self.logo_label.pack(padx=20, pady=(30, 5))

        self.version_label = ctk.CTkLabel(
            self.sidebar, text="Enterprise Edition v2.6", text_color=("#9ca3af", "#71717a"), font=ctk.CTkFont(size=11, family="Segoe UI")
        )
        self.version_label.pack(padx=20, pady=(0, 30))

        
        self.lbl_autor = ctk.CTkLabel(
            self.sidebar, text="APS ENGENHARIA", text_color="#3b82f6", font=ctk.CTkFont(size=12, weight="bold", family="Segoe UI")
        )
        self.lbl_autor.pack(side="bottom", pady=(0, 20), padx=20)

        # ─── ÁREA PRINCIPAL COM RECURSO DE ABAS (TABS) ──────────────────────
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(side="right", expand=True, fill="both", padx=20, pady=20)

        self.tab_view = ctk.CTkTabview(
            self.main_container, 
            segmented_button_fg_color=("#e4e4e7", "#1f2937"),
            segmented_button_selected_color="#3b82f6",
            segmented_button_selected_hover_color="#2563eb",
            text_color=("#18181b", "#e4e4e7")
        )
        self.tab_view.pack(fill="both", expand=True)

        self.tab_home = self.tab_view.add("🏠 Dashboard de Introdução")
        self.tab_process = self.tab_view.add("⚡ Motor de Processamento LCI")
        self.tab_quality = self.tab_view.add("🧪 Testes de Qualidade e Performance")

        # Construir as telas
        self.construir_tela_home()
        self.construir_tela_processamento()
        self.construir_tela_qualidade()

        # ─── BARRA DE STATUS INFERIOR 
        self.status_bar = ctk.CTkFrame(self.main_container, height=35, fg_color=("#e4e4e7", "#1f2937"), corner_radius=6)
        self.status_bar.pack(fill="x", pady=(15, 0))
        
        self.status_label = ctk.CTkLabel(
            self.status_bar, 
            text="🟢 Kernel Lógico operacional. Pronto para análise de Ciclo de Vida.", 
            font=ctk.CTkFont(size=12, family="Segoe UI"),
            text_color=("#047857", "#10b981"),
            anchor="w"
        )
        self.status_label.pack(side="left", padx=15, pady=4)

    # ─── ABA 1: CONSTRUÇÃO DA TELA DE BOAS-VINDAS
    def construir_tela_home(self):
        banner = ctk.CTkFrame(self.tab_home, fg_color=("#e0e7ff", "#1e1b4b"), border_color=("#c7d2fe", "#312e81"), border_width=1, corner_radius=12)
        banner.pack(fill="x", padx=20, pady=20)

        lbl_welcome = ctk.CTkLabel(
            banner, 
            text="Bem-vindo ao Simulador de Álgebra Emergética SCALE", 
            font=ctk.CTkFont(size=24, weight="bold", family="Segoe UI"),
            text_color=("#4338ca", "#818cf8")
        )
        lbl_welcome.pack(pady=(25, 8), padx=20)

        lbl_sub = ctk.CTkLabel(
            banner, 
            text="Análise Quantitativa do Trabalho da Natureza Integrada à Engenharia de Software", 
            font=ctk.CTkFont(size=14, family="Segoe UI"),
            text_color=("#1e40af", "#93c5fd")
        )
        lbl_sub.pack(pady=(0, 25), padx=20)

        cards_frame = ctk.CTkFrame(self.tab_home, fg_color="transparent")
        cards_frame.pack(fill="both", expand=True, padx=20, pady=10)
        cards_frame.columnconfigure((0, 1), weight=1, uniform="equal")
        cards_frame.rowconfigure(0, weight=1)

        card_1 = ctk.CTkFrame(cards_frame, fg_color=("#ffffff", "#18181b"), border_color=("#e4e4e7", "#27272a"), border_width=1, corner_radius=8)
        card_1.grid(row=0, column=0, padx=15, pady=10, sticky="nsew")

        title_1 = ctk.CTkLabel(card_1, text="🌎 O Conceito de Emergia", font=ctk.CTkFont(size=18, weight="bold", family="Segoe UI"), text_color=("#1d4ed8", "#3b82f6"))
        title_1.pack(anchor="w", padx=25, pady=(20, 15))

        txt_1 = (
            "Emergia é a quantidade total de energia que foi necessária, direta e indiretamente, "
            "para produzir um bem ou serviço. Ela mede o esforço real dos ecossistemas acumulado ao longo do tempo.\n\n"
            "Com ela, é possível colocar na mesma escala fluxos muito diferentes como radiação solar, "
            "água e minerais usando uma unidade comum: o Solar Energy Joule (sej)."
        )
        lbl_txt_1 = ctk.CTkLabel(card_1, text=txt_1, font=ctk.CTkFont(size=13, family="Segoe UI"), text_color=("#3f3f46", "#d4d4d8"), justify="left", wraplength=480)
        lbl_txt_1.pack(anchor="w", padx=25, pady=5)

        card_2 = ctk.CTkFrame(cards_frame, fg_color=("#ffffff", "#18181b"), border_color=("#e4e4e7", "#27272a"), border_width=1, corner_radius=8)
        card_2.grid(row=0, column=1, padx=15, pady=10, sticky="nsew")

        title_2 = ctk.CTkLabel(card_2, text="⚙️ Como o SCALE funciona", font=ctk.CTkFont(size=18, weight="bold", family="Segoe UI"), text_color=("#047857", "#10b981"))
        title_2.pack(anchor="w", padx=25, pady=(20, 15))

        txt_2 = (
            "O SCALE lê arquivos de Inventário do Ciclo de Vida (LCI) em formato CSV e calcula a emergia "
            "de cada insumo listado.\n\n"
            "Para cada fluxo, o sistema multiplica a quantidade pelo valor de transformidade correspondente "
            "seguindo a álgebra de Odum. Ao final, apresenta o total do sistema em gráfico e gera um "
            "relatório exportável em TXT ou PDF."
        )
        lbl_txt_2 = ctk.CTkLabel(card_2, text=txt_2, font=ctk.CTkFont(size=13, family="Segoe UI"), text_color=("#3f3f46", "#d4d4d8"), justify="left", wraplength=480)
        lbl_txt_2.pack(anchor="w", padx=25, pady=5)

        btn_start = ctk.CTkButton(
            self.tab_home, 
            text="Acessar Console de Cálculos e Gráficos →", 
            font=ctk.CTkFont(size=14, weight="bold", family="Segoe UI"),
            fg_color="#2563eb", 
            hover_color="#1d4ed8", 
            height=45,
            command=lambda: self.tab_view.set("⚡ Motor de Processamento LCI")
        )
        btn_start.pack(pady=25)

    # ─── ABA 2: ÁREA DE ENGENHARIA DE MATRIZES ────────────────────────────────
    def construir_tela_processamento(self):
        self.frame_botoes = ctk.CTkFrame(self.tab_process, fg_color=("#ffffff", "#18181b"), border_color=("#e4e4e7", "#27272a"), border_width=1, corner_radius=10)
        self.frame_botoes.pack(fill="x", padx=15, pady=15)

        self.btn_csv = ctk.CTkButton(
            self.frame_botoes, text="📂 Importar LCI (.csv)", fg_color="#3b82f6", hover_color="#1d4ed8", font=ctk.CTkFont(weight="bold", family="Segoe UI"), command=self.selecionar_csv
        )
        self.btn_csv.pack(side="left", padx=8, pady=15, expand=True, fill="x")

        self.btn_calcular = ctk.CTkButton(
            self.frame_botoes, text="⚡ Calcular Matriz", fg_color="#16a34a", hover_color="#15803d", font=ctk.CTkFont(weight="bold", family="Segoe UI"), command=self.calcular_dados
        )
        self.btn_calcular.pack(side="left", padx=8, pady=15, expand=True, fill="x")

        self.btn_aleatorio = ctk.CTkButton(
            self.frame_botoes, text="🎲 Dados Aleatórios", fg_color="#7c3aed", hover_color="#6d28d9", font=ctk.CTkFont(weight="bold", family="Segoe UI"), command=self.gerar_dados_aleatorios
        )
        self.btn_aleatorio.pack(side="left", padx=8, pady=15, expand=True, fill="x")

        self.btn_txt = ctk.CTkButton(
            self.frame_botoes, text="📁 Exportar TXT", fg_color="#ea580c", hover_color="#c2410c", font=ctk.CTkFont(weight="bold", family="Segoe UI"), command=self.exportar_txt
        )
        self.btn_txt.pack(side="left", padx=8, pady=15, expand=True, fill="x")

        self.btn_pdf = ctk.CTkButton(
            self.frame_botoes, text="📄 Gerar PDF", fg_color="#e11d48", hover_color="#be123c", font=ctk.CTkFont(weight="bold", family="Segoe UI"), command=self.exportar_pdf
        )
        self.btn_pdf.pack(side="left", padx=8, pady=15, expand=True, fill="x")

        self.btn_tema = ctk.CTkButton(
            self.frame_botoes, text="🌗 Alternar Tema", fg_color="#4b5563", hover_color="#374151", font=ctk.CTkFont(weight="bold", family="Segoe UI"), command=self.alternar_tema
        )
        self.btn_tema.pack(side="left", padx=8, pady=15, expand=True, fill="x")

        self.btn_limpar = ctk.CTkButton(
            self.frame_botoes, text="🧹 Limpar", fg_color="#991b1b", hover_color="#7f1d1d", font=ctk.CTkFont(weight="bold", family="Segoe UI"), command=self.limpar_dados
        )
        self.btn_limpar.pack(side="left", padx=8, pady=15, expand=True, fill="x")

        self.body_frame = ctk.CTkFrame(self.tab_process, fg_color="transparent")
        self.body_frame.pack(fill="both", expand=True, padx=5, pady=5)
        self.body_frame.columnconfigure(0, weight=1)
        self.body_frame.columnconfigure(1, weight=1)

        self.frame_resultados = ctk.CTkFrame(self.body_frame, fg_color=("#f8f9fa", "#09090b"), border_color=("#e4e4e7", "#27272a"), border_width=1, corner_radius=8)
        self.frame_resultados.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        lbl_term_title = ctk.CTkLabel(self.frame_resultados, text="📋 TERMINAL DE RELATÓRIOS TÉCNICOS INTEGRADOS", font=ctk.CTkFont(size=12, weight="bold", family="Segoe UI"), text_color=("#71717a", "#a1a1aa"))
        lbl_term_title.pack(anchor="w", padx=15, pady=(12, 8))

        cor_fonte_terminal = ("#1e3a8a", "#34d399")
        self.resultados = ctk.CTkTextbox(
            self.frame_resultados, font=ctk.CTkFont(family="Consolas", size=12), fg_color=("#ffffff", "#09090b"), text_color=cor_fonte_terminal
        )
        self.resultados.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.frame_grafico = ctk.CTkFrame(self.body_frame, fg_color=("#f8f9fa", "#18181b"), border_color=("#e4e4e7", "#27272a"), border_width=1, corner_radius=8)
        self.frame_grafico.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        self.lbl_graf_title = ctk.CTkLabel(self.frame_grafico, text="📊 DISTRIBUIÇÃO E MÉDIAS DO IMPACTO AMBIENTAL", font=ctk.CTkFont(size=12, weight="bold", family="Segoe UI"), text_color=("#71717a", "#a1a1aa"))
        self.lbl_graf_title.pack(anchor="w", padx=15, pady=(12, 8))

        self.container_grafico_interno = ctk.CTkFrame(self.frame_grafico, fg_color="transparent")
        self.container_grafico_interno.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.body_frame.rowconfigure(0, weight=1)
        self.mostrar_instrucoes_fundo_terminal()

    # ─── ABA 3:TESTES DE QUALIDADE (TDD/PERFORMANCE) ───
    def construir_tela_qualidade(self):
        # Frame de Instruções e Botões de Teste
        self.frame_ctrl_testes = ctk.CTkFrame(self.tab_quality, fg_color=("#ffffff", "#18181b"), border_color=("#e4e4e7", "#27272a"), border_width=1, corner_radius=10)
        self.frame_ctrl_testes.pack(fill="x", padx=15, pady=15)

        lbl_desc_testes = ctk.CTkLabel(
            self.frame_ctrl_testes, 
            text="🧪 Suite de Homologação de Engenharia de Software (TDD/BDD & Performance)",
            font=ctk.CTkFont(size=14, weight="bold", family="Segoe UI"),
            text_color=("#3b82f6", "#60a5fa")
        )
        lbl_desc_testes.pack(side="left", padx=20, pady=15)

        self.btn_disparar_testes = ctk.CTkButton(
            self.frame_ctrl_testes, text="🚀 Disparar Suite de Testes", fg_color="#2563eb", hover_color="#1d4ed8", 
            font=ctk.CTkFont(weight="bold", family="Segoe UI"), height=40, command=self.executar_suite_testes_visual
        )
        self.btn_disparar_testes.pack(side="right", padx=20, pady=15)

        # Terminal de Saída dos Diagnósticos de Teste
        self.frame_console_testes = ctk.CTkFrame(self.tab_quality, fg_color=("#f8f9fa", "#0c0a09"), border_color=("#e4e4e7", "#2c2523"), border_width=1, corner_radius=8)
        self.frame_console_testes.pack(fill="both", expand=True, padx=15, pady=10)

        lbl_title_console = ctk.CTkLabel(self.frame_console_testes, text="💻 TERMINAL CORE DIAGNOSTIC LOG", font=ctk.CTkFont(size=12, weight="bold", family="Segoe UI"), text_color="#a8a29e")
        lbl_title_console.pack(anchor="w", padx=15, pady=(12, 8))

        self.console_testes = ctk.CTkTextbox(
            self.frame_console_testes, font=ctk.CTkFont(family="Consolas", size=12), fg_color=("#ffffff", "#0c0a09"), text_color="#f59e0b"
        )
        self.console_testes.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        
        self.console_testes.insert(
            "1.0",
            "[SISTEMA DE AUDITORIA SCALE] Pronto para iniciar a varredura lógica.\n"
            "Clique no botão superior para rodar os testes unitários, integração de arquivos LCI e testes de estresse de velocidade."
        )

    # ─── LÓGICA DE EXECUÇÃO INTERNA
    def verificar_teste(self, condicao, nome_teste):
        if condicao:
            self.console_testes.insert("end", f"  ✔ [PASSOU] {nome_teste}\n")
            return 1
        else:
            self.console_testes.insert("end", f"  ❌ [FALHOU] {nome_teste}\n")
            return 0

    def executar_suite_testes_visual(self):
        self.console_testes.delete("1.0", "end")
        self.console_testes.insert("end", "⏳ [INICIANDO SUITE] Inicializando UnitTest Framework interno...\n\n")
        self.update()
        time.sleep(0.3)

        testes_passados = 0
        total_testes = 5  

        # --- 1. Testes Unitários ---
        self.console_testes.insert("end", "🔹 MÓDULO 1: Verificação de Testes Unitários Matemáticos (Álgebra de Odum)\n")
        
        # Teste 1: Multiplicação 
        res_sucesso = calcular_emergia(1200.0, 3000.0) == 3600000.0
        testes_passados += self.verificar_teste(res_sucesso, "test_calcular_emergia_sucesso (1200 * 3000 = 3.6M sej)")
        
        # Teste 2: Entradas Nulas
        res_nulo = calcular_emergia(0.0, 4500.0) == 0.0 and calcular_emergia(250.0, 0.0) == 0.0
        testes_passados += self.verificar_teste(res_nulo, "test_calcular_emergia_valores_zerados (Tratamento de fluxos zerados)")

        # Teste 3: Validação Limite de Negativos
        try:
            calcular_emergia(-5.0, 1000.0)
            res_negativo = False
        except ValueError:
            res_negativo = True
        testes_passados += self.verificar_teste(res_negativo, "test_calcular_emergia_limite_valores_negativos (Interrupção de erros de entrada)")

        self.update()
        time.sleep(0.3)

        # --- 2. Teste de Integração ---
        self.console_testes.insert("end", "\n🔹 MÓDULO 2: Integração de Banco de Dados de Ciclo de Vida (Mapeador LCI .csv)\n")
        
        # Cria e remove arquivo temporário para validar a integração do ecossistema de arquivos
        arq_temp = "dados/temp_teste_integracao.csv"
        os.makedirs("dados", exist_ok=True)
        try:
            with open(arq_temp, mode="w", newline="", encoding="utf-8") as f:
                escritor = csv.writer(f)
                escritor.writerow(["Recurso", "Quantidade", "Transformidade"])
                escritor.writerow(["Radiação Solar", "5000.0", "1.0"])
                escritor.writerow(["Precipitação", "10.0", "20000.0"])

            total_acumulado = 0
            with open(arq_temp, newline="", encoding="utf-8") as csvfile:
                leitor = csv.DictReader(csvfile)
                for linha in leitor:
                    total_acumulado += calcular_emergia(float(linha["Quantidade"]), float(linha["Transformidade"]))
            
            res_integracao = total_acumulado == 205000.0
            if os.path.exists(arq_temp):
                os.remove(arq_temp)
        except Exception:
            res_integracao = False

        testes_passados += self.verificar_teste(res_integracao, "test_integracao_leitura_e_calculo_matriz_lci (Persistência CSV -> Lógica)")
        
        self.update()
        time.sleep(0.3)

        # --- 3. Testes de Performance 
        self.console_testes.insert("end", "\n🔹 MÓDULO 3: Testes de Estresse de Performance em Alta Escala LCI\n")
        
        fluxos_massa = [(float(i), 550.5) for i in range(10000)]
        
        tempo_inicio = time.time()
        for qtd, transf in fluxos_massa:
            calcular_emergia(qtd, transf)
        tempo_final = time.time()
        
        tempo_total_execucao = tempo_final - tempo_inicio
        
        res_performance = tempo_total_execucao < 0.5
        testes_passados += self.verificar_teste(res_performance, f"test_desempenho_estresse (Processamento massivo de 10.000 fluxos simultâneos)")
        
        # Mostra o tempo exato destacado conforme solicitado
        self.console_testes.insert("end", f"  ⏱️ TEMPO CRONOMETRADO: {tempo_total_execucao:.4f} segundos para 10.000 iterações.\n")

        self.update()
        time.sleep(0.2)

        # --- Conclusão Final do Relatório
        self.console_testes.insert("end", "\n======================================================================\n")
        if testes_passados == total_testes:
            self.console_testes.insert("end", f"🟢 STATUS DA SUITE: OK (Passou em 5 de 5 testes mapeados)\n")
            self.console_testes.configure(text_color=("#047857", "#10b981")) # Muda para verde em caso de sucesso total
            self.status_label.configure(text=f"✅ Suite de Testes concluída com sucesso! 10.000 fluxos em {tempo_total_execucao:.4f}s", text_color=("#047857", "#10b981"))
        else:
            self.console_testes.insert("end", "🔴 STATUS DA SUITE: FALHA (Detectada quebra de contrato lógico de software)\n")
            self.console_testes.configure(text_color="#ef4444")

    # ─── COMPORTAMENTOS DO SISTEMA ───────────────────────────────────────────

    def mostrar_instrucoes_fundo_terminal(self):
        texto_ajuda = (
            "┌─────────────────────────────────────────────────────────┐\n"
            "   SISTEMA DE ÁLGEBRA DE INVENTÁRIOS DE CICLO DE VIDA (LCI)   \n"
            "└─────────────────────────────────────────────────────────┘\n\n"
            "AGUARDANDO PROCESSO DE ENTRADA...\n\n"
            "» Carregue planilhas estruturadas pelo botão de importação LCI.\n"
            "» Ou clique em 'Dados Aleatórios' para realizar testes de estresse rápidos.\n"
            "» Os relatórios salvos em TXT/PDF conterão todos os metadados oficiais."
        )
        self.resultados.delete("1.0", "end")
        self.resultados.insert("1.0", texto_ajuda)

    def selecionar_csv(self):
        caminho = filedialog.askopenfilename(title="Selecionar arquivo LCI (CSV)", filetypes=[("CSV", "*.csv")])
        if caminho:
            self.arquivo_csv = caminho
            self.status_label.configure(text=f"📂 Banco LCI Ativo: {self.arquivo_csv}", text_color=("#2563eb", "#3b82f6"))

    def calcular_dados(self):
        total_sistema = 0
        self.dados_emergia.clear()
        self.resultados.delete("1.0", "end")

        timestamp = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
        self.resultados.insert(
            "end",
            f"=========================================================\n"
            f"          RELATÓRIO TÉCNICO DE ENGENHARIA DE MATRIZES      \n"
            f"          SISTEMA SCALE - EMISSÃO EM: {timestamp}        \n"
            f"=========================================================\n\n"
            f"Origem do Inventário: {os.path.basename(self.arquivo_csv)}\n"
            f"Métrica Padrão: Solar Energy Joules (sej)\n\n"
            f"---------------------------------------------------------\n"
        )

        try:
            with open(self.arquivo_csv, newline="", encoding="utf-8") as csvfile:
                leitor = csv.DictReader(csvfile)
                contador = 0

                for row in leitor:
                    recurso = row["Recurso"]
                    quantidade = float(row["Quantidade"])
                    transformidade = float(row["Transformidade"])

                    emergia = calcular_emergia(quantidade, transformidade)
                    total_sistema += emergia
                    self.dados_emergia.append((recurso, emergia))
                    contador += 1

                    self.resultados.insert(
                        "end",
                        f" ◆ [{contador:02d}] FLUXO DO ECOSSISTEMA: {recurso}\n"
                        f"   │  Massa/Energia inserida: {quantidade:,.2f}\n"
                        f"   │  Transformidade Unitária: {transformidade:,.2f} sej/u\n"
                        f"   └─► Memória Emergética Equivalente: {emergia:,.2f} sej\n"
                        f"---------------------------------------------------------\n",
                    )

            self.finalizar_exibicao_calculo(total_sistema, contador)

        except Exception as erro:
            messagebox.showerror("Erro LCI", f"Erro crítico na validação das colunas da planilha:\n{erro}")

    def gerar_dados_aleatorios(self):
        total_sistema = 0
        self.dados_emergia.clear()
        self.resultados.delete("1.0", "end")

        timestamp = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
        self.resultados.insert(
            "end",
            f"=========================================================\n"
            f"          SIMULAÇÃO EXPERIMENTAL DE FLUXOS DINÂMICOS       \n"
            f"          SISTEMA SCALE - EMISSÃO EM: {timestamp}        \n"
            f"=========================================================\n\n"
            f"Modo Operacional: Parâmetros Randômicos de Ciclo de Vida\n"
            f"Métrica Padrão: Solar Energy Joules (sej)\n\n"
            f"---------------------------------------------------------\n"
        )

        lista_recursos = ["Radiação Solar", "Precipitação", "Células Eólicas", "Nutrientes Solo", "Biomassa", "Energia Geotérmica", "Eletricidade Grid"]
        quantidade_fluxos = random.randint(4, 7)
        recursos_escolhidos = random.sample(lista_recursos, quantidade_fluxos)

        # ⏱️ INÍCIO DO CRONÔMETRO DE PERFORMANCE DOS DADOS ALEATÓRIOS
        tempo_inicio = time.time()

        contador = 0
        for recurso in recursos_escolhidos:
            quantidade = round(random.uniform(500.0, 75000.0), 2)
            transformidade = round(random.uniform(10.0, 120000.0), 2)

            emergia = calcular_emergia(quantidade, transformidade)
            total_sistema += emergia
            self.dados_emergia.append((recurso, emergia))
            contador += 1

            self.resultados.insert(
                "end",
                f" 🎲 [{contador:02d}] FLUXO SIMULADO: {recurso}\n"
                f"   │  Massa/Energia Randômica: {quantidade:,.2f}\n"
                f"   │  Transformidade Sorteada: {transformidade:,.2f} sej/u\n"
                f"   └─► Memória Emergética Equivalente: {emergia:,.2f} sej\n"
                f"---------------------------------------------------------\n",
            )

        # ⏱️ FIM DO CRONÔMETRO
        tempo_final = time.time()
        tempo_calculo = tempo_final - tempo_inicio

        self.finalizar_exibicao_calculo(total_sistema, contador)
        
        # Exibe o feedback de sucesso E o tempo que levou para processar esses dados aleatórios na barra inferior!
        self.status_label.configure(
            text=f"🎲 Matriz experimental calculada em {tempo_calculo:.4f} segundos ({contador} fluxos simulados).", 
            text_color=("#6d28d9", "#a78bfa")
        )

    def finalizar_exibicao_calculo(self, total_sistema, contador):
        self.resultados.insert(
            "end",
            f"\n=========================================================\n"
            f" RESUMO CONSOLIDADO DO BALANÇO DO ECOSSISTEMA\n"
            f"=========================================================\n"
            f"  ▪ COMPILAÇÃO DA ÁLGEBRA: {contador} fluxos computados.\n"
            f"  ▪ EMERGIA ACUMULADA DO SISTEMA: {total_sistema:,.2f} sej\n"
            f"=========================================================\n",
        )
        if "SIMULAÇÃO" not in self.resultados.get("1.0", "2.0"):
            self.status_label.configure(text=f"✅ Matriz do Ciclo de Vida calculada com sucesso ({contador} fluxos).", text_color=("#047857", "#10b981"))
        self.desenhar_grafico()

    def desenhar_grafico(self):
        for widget in self.container_grafico_interno.winfo_children():
            widget.destroy()

        if not self.dados_emergia:
            return

        recursos = [item[0] for item in self.dados_emergia]
        valores = [item[1] for item in self.dados_emergia]

        modo_escuro = ctk.get_appearance_mode() == "Dark"
        cor_texto = "#e4e4e7" if modo_escuro else "#18181b"
        cor_fundo_grafico = "#18181b" if modo_escuro else "#ffffff"

        figura = plt.Figure(figsize=(6, 5), dpi=100)
        figura.patch.set_facecolor(cor_fundo_grafico)

        grafico = figura.add_subplot(111)
        grafico.set_facecolor(cor_fundo_grafico)

        cm = plt.get_cmap('viridis')
        cores_individuais = [cm(i / len(valores)) for i in range(len(valores))]

        barras = grafico.bar(recursos, valores, color=cores_individuais, edgecolor=cor_texto, width=0.45, alpha=0.9)
        
        media_emergia = sum(valores) / len(valores)
        grafico.axhline(media_emergia, color="#ef4444", linestyle="--", linewidth=1.5, label=f"Média do Sistema ({media_emergia:,.0f})")

        grafico.set_xticklabels(recursos, rotation=22, ha="right", fontsize=9, color=cor_texto)
        grafico.set_ylabel("Quantidade de Emergia (sej)", color=cor_texto, fontsize=10, fontweight="bold")
        grafico.tick_params(colors=cor_texto, labelsize=9)
        grafico.legend(loc="upper right", facecolor=cor_fundo_grafico, edgecolor="none", labelcolor=cor_texto, fontsize=9)
        
        for spine in grafico.spines.values():
            spine.set_visible(False)
        grafico.grid(axis='y', linestyle=':', alpha=0.3, color=cor_texto)

        figura.tight_layout()

        canvas_grafico = FigureCanvasTkAgg(figura, master=self.container_grafico_interno)
        canvas_grafico.draw()
        canvas_grafico.get_tk_widget().pack(fill="both", expand=True, padx=5, pady=5)

    def exportar_txt(self):
        conteudo = self.resultados.get("1.0", "end-1c")
        if "RESUMO CONSOLIDADO" not in conteudo:
            messagebox.showwarning("Aviso de Processamento", "Por favor, compute os dados de uma matriz antes de extrair os relatórios.")
            return

        nome_arquivo = f"relatorio_lci_{datetime.now().strftime('%d%m%Y_%H%M%S')}.txt"
        with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo)
        messagebox.showinfo("Exportação Concluída", f"Relatório texto gerado com sucesso:\n{os.path.abspath(nome_arquivo)}")

    def exportar_pdf(self):
        conteudo = self.resultados.get("1.0", "end-1c")
        if "RESUMO CONSOLIDADO" not in conteudo:
            messagebox.showwarning("Aviso de Processamento", "Por favor, compute os dados de uma matriz antes de extrair os relatórios.")
            return

        nome_pdf = f"relatorio_lci_{datetime.now().strftime('%d%m%Y_%H%M%S')}.pdf"
        pdf = canvas.Canvas(nome_pdf)
        pdf.setFont("Helvetica-Bold", 13)

        y = 800
        pdf.drawString(50, y, "SCALE EMERGER - DOCUMENTO OFICIAL DE ENGENHARIA AMBIENTAL")
        y -= 15
        pdf.setFont("Helvetica", 9)
        pdf.drawString(50, y, f"Emitido automaticamente em conformidade com as Regras de Álgebra de Odum via SysLog.")
        y -= 30

        pdf.setFont("Courier", 9) 
        for linha in conteudo.split("\n"):
            pdf.drawString(45, y, linha)
            y -= 15
            if y < 50:
                pdf.showPage()
                y = 800
                pdf.setFont("Courier", 9)
        pdf.save()
        messagebox.showinfo("Documento Emitido", f"PDF oficial de engenharia gerado com sucesso:\n{os.path.abspath(nome_pdf)}")

    def alternar_tema(self):
        if ctk.get_appearance_mode() == "Light":
            ctk.set_appearance_mode("Dark")
            self.resultados.configure(text_color="#34d399")
        else:
            ctk.set_appearance_mode("Light")
            self.resultados.configure(text_color="#1e3a8a")
        self.desenhar_grafico()

    def limpar_dados(self):
        self.dados_emergia.clear()
        for widget in self.container_grafico_interno.winfo_children():
            widget.destroy()
        self.mostrar_instrucoes_fundo_terminal()
        self.status_label.configure(text="🧹 Memória de matrizes resetada com sucesso.", text_color=("#047857", "#10b981"))


def iniciar_tela():
    app = AppEmergia()
    app.mainloop()


if __name__ == "__main__":
    iniciar_tela()