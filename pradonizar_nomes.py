#===Convertidor de nomes para o formato padrão upper case===

#1. Abrir o arquivo de entrada e ler os nomes 
with open('nomes.txt','r', encoding='utf-8') as arquivo_entrada:
    nomes = arquivo_entrada.readlines()
    
#for i in nomes:
#    print(i.strip().upper())  # Exibe cada nome sem o caractere de nova linha (\n)

#2. Abrir o arquivo de saída para escrita e converter os nomes para upper case
with open('nomes_padronizados.txt','w', encoding='utf-8') as arquivo_saida:
    for nome in nomes:
        #3. Escrever os nomes convertidos no arquivo de saída
        #STRIP() remove os espaços em branco no início e no final da string
        #UPPER() converte a string para letras maiúsculas
        arquivo_saida.write(nome.upper())  # Adiciona um caractere de nova linha após cada nome

print("Nomes atualizados foram salvos em 'nomes_padronizados.txt'")