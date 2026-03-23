# Programa par acalculo de consumo de energia
# nome: Isabelly Evangelista Gois

# Entrada
nome_aparelho = input("Olá, digite o nome do seu aparelho: ")
potência_em_watts = float(input("Agora digite a potência em watts: "))
tempo_de_uso_estimado = float(input("tempo de uso diário em horas: "))

# processamento
consumo_mensal = (potência_em_watts * tempo_de_uso_estimado * 30)/1000

# Saida
print = (input(f"aparelho: {nome_aparelho} "))
print = (input(f"calculo estipulado: {consumo_mensal:.2f}  "))