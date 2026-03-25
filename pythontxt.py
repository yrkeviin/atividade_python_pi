# with open('teste1.txt', 'a', encoding='utf-8') as arq:
#    arq.write('\n\nCachaça')

nome_arquivo = str(input('Digite o nome do arquivo txt: '))

try:
    with open (nome_arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()
        print(conteudo)
except FileNotFoundError:
    print('Arquivo não encontrado')
    with open (nome_arquivo, 'a', encoding='utf-8') as arq:
        arq.write('Arquivo criado!')