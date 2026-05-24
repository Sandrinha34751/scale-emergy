import csv
import os
import sys
import time
import unittest

# CONFIGURAÇÃO DE CAMINHO: Ajusta o sistema para que o Python consiga localizar
# as pastas internas do projeto (como a pasta 'calculos') ao rodar o teste.
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

# Importa a função matemática real que será testada neste arquivo
from calculos.emergia import calcular_emergia


class TestSistemaEmergiaSCALE(unittest.TestCase):

    def setUp(self):
        """Configuração inicial: Executada AUTOMATICAMENTE antes de cada teste começar."""
        # Garante que a pasta de dados exista e define o caminho do arquivo temporário de teste
        os.makedirs("dados", exist_ok=True)
        self.arquivo_teste_csv = "dados/dados_teste_integracao.csv"

    def tearDown(self):
        """Limpeza: Executada AUTOMATICAMENTE após o fim de cada teste."""
        if os.path.exists(self.arquivo_teste_csv):
            os.remove(self.arquivo_teste_csv)

    # ─── 1. TESTES UNITÁRIOS (Testam funções isoladas) ─────────────────────────
    
    def test_calcular_emergia_sucesso(self):
        """Testa se a multiplicação base da Álgebra Emergética de Odum funciona corretamente."""
        quantidade = 1200.0
        transformidade = 3000.0
        resultado_esperado = 3600000.0
        # assertEqual: Verifica se o cálculo da função é exatamente igual ao esperado
        self.assertEqual(calcular_emergia(quantidade, transformidade), resultado_esperado)

    def test_calcular_emergia_valores_zerados(self):
        """Testa o comportamento do multiplicador com fluxos ou transformidades nulas."""
        # Garante que qualquer multiplicação por zero retorne zero
        self.assertEqual(calcular_emergia(0.0, 4500.0), 0.0)
        self.assertEqual(calcular_emergia(250.0, 0.0), 0.0)

    def test_calcular_emergia_limite_valores_negativos(self):
        """Garante que entradas inválidas (valores negativos) quebrem com erro."""
        # assertRaises: Verifica se o sistema gera um erro (ValueError) caso receba números negativos
        with self.assertRaises(ValueError):
            calcular_emergia(-5.0, 1000.0)
        with self.assertRaises(ValueError):
            calcular_emergia(150.0, -10.0)

    # ─── 2. TESTES DE INTEGRAÇÃO (Testa o funcionamento de componentes juntos) ──
    
    def test_integracao_leitura_e_calculo_matriz_lci(self):
        """Garante a integração entre o formato de arquivo do LCI (.csv) e o motor matemático."""
        # PASSO 1: Cria e escreve um arquivo CSV simulado em disco
        with open(self.arquivo_teste_csv, mode="w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow(["Recurso", "Quantidade", "Transformidade"])
            escritor.writerow(["Radiação Solar", "5000.0", "1.0"])
            escritor.writerow(["Precipitação", "10.0", "20000.0"])

        # PASSO 2: Abre o arquivo criado, lê as linhas e soma a emergia calculada
        total_acumulado = 0
        with open(self.arquivo_teste_csv, newline="", encoding="utf-8") as csvfile:
            leitor = csv.DictReader(csvfile)
            for linha in leitor:
                q = float(linha["Quantidade"])
                t = float(linha["Transformidade"])
                total_acumulado += calcular_emergia(q, t)

        # PASSO 3: Confere se a soma final bate com a matemática esperada (5000*1 + 10*20000 = 205000)
        self.assertEqual(total_acumulado, 205000.0)

    # ─── 3. TESTES DE DESEMPENHO (Mede velocidade e eficiência) ────────────────
    
    def test_desempenho_estresse_alta_escala_lci(self):
        """Mede o tempo gasto pelo sistema para processar volumes massivos de dados."""
        # Cria uma lista na memória simulando 10.000 fluxos de uma vez
        fluxos_massa = [(float(i), 550.5) for i in range(10000)]

        # Captura o horário exato de início
        tempo_inicio = time.time()
        for qtd, transf in fluxos_massa:
            calcular_emergia(qtd, transf)
        # Captura o horário exato de término
        tempo_final = time.time()
        
        tempo_total_execucao = tempo_final - tempo_inicio
        print(f"\n⏱️ [TESTE DE DESEMPENHO] 10.000 fluxos LCI computados em: {tempo_total_execucao:.4f} segundos.")
        
        # assertLess: Valida se o tempo de execução foi MENOR do que 0.5 segundos (meta de performance)
        self.assertLess(tempo_total_execucao, 0.5)


if __name__ == "__main__":
    # Comando que inicializa e roda todos os testes configurados acima
    unittest.main()