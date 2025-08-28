'''
Você foi contratado para criar um pequeno sistema que analisa uma lista de endereços de e-mail de
alunos da FIAP e gera um relatório.
 ▪ O programa deve:
 ▪ Receber uma lista de e-mails digitada pelo usuário (separados por vírgula).
 ▪ Exemplo: joao.silva@fiap.com.br, maria.souza@fiap.com.br, ana.paula@fiap.com.br
 ▪ Separar cada e-mail em:
 ▪ Nome de usuário (parte antes do @)
 ▪ Domínio (parte depois do @)
 ▪ Contar quantos e-mails pertencem a cada domínio usando um dicionário
'''

# Receber a lista de emails
entrada = input("Digite os emails separados por virgula: ")
lista_emails = entrada.split(",") # split separa a string toda vez que tem uma virgula

# criando dicionario de contagem dos dominios
contagem_dominio = dict()

# Separar nome de usuario e dominio em cada email da lista
for email in lista_emails:
    usuario, dominio = email.split("@") # separa usuario e dominio com base no @

    if dominio not in contagem_dominio: # se o dominio nao estiver ja no dicionario
        contagem_dominio[dominio] = 1 # ele o coloca
    else:
        contagem_dominio[dominio] += 1 # se não, ele add a contagem ja existente

for dominio, qtd in contagem_dominio.items(): # Para cada par de chave e valor no dicionário, me dê a chave (dominio) e o valor (qtd)
    print(f"{dominio}: {qtd} e-mail(s)")

# .items() --> retorna uma sequencia de tupla, onde cada uma tem: dominio (chave), qunat emails (valor)
# qtd criada automaticamente dentro do for, pq python esta desempacotando cada tupla (dominio, qtd)
# a cada laço: dominio recebe a chave atual, qtd recebe o valor atual



