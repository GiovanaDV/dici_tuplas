'''
 ▪ Você foi contratado para criar um pequeno sistema que analisa uma lista de endereços de e-mail de
alunos da FIAP e gera um relatório.
 ▪ O programa deve:
 ▪ Criar uma tupla com todos os nomes de usuário e exibir o primeiro e o último.
 ▪ Trocar a ordem do primeiro e último nome de usuário usando atribuição de tupla (sem variável temporária).
 ▪ Exibir o relatório final, por exemplo:
 ▪ Relatório:
 ▪ Quantidade de e-mails por domínio:
 ▪ fiap.com.br: 3
 ▪ Lista de usuários: ('ana.paula', 'joao.silva', 'maria.souza')
 ▪ Após troca de posições: ('maria.souza', 'joao.silva', 'ana.paula'
'''

# Receber a lista de emails do usuário
entrada = input("Digite os emails separados por vírgula: ")
# Exemplo de entrada: joao.silva@fiap.com.br, maria.souza@fiap.com.br, ana.paula@fiap.com.br

# Separar os emails em uma lista usando vírgula como separador
lista_emails = entrada.split(",")

# Lista para armazenar apenas os nomes de usuário
lista_usuarios = []

# Percorrer cada email na lista
for email in lista_emails:
    usuario, dominio = email.split("@")  # Separa usuário e domínio
    lista_usuarios.append(usuario)       # Adiciona o usuário à lista

# Transformar a lista de usuários em tupla (imutável)
tupla_usuarios = tuple(lista_usuarios)

# Exibir primeiro e último usuário da tupla
print("Primeiro usuário:", tupla_usuarios[0])
print("Último usuário:", tupla_usuarios[-1])

# Trocar primeiro e último usuário usando atribuição de tupla
# sem usar variável temporária
tupla_usuarios = (tupla_usuarios[-1],) + tupla_usuarios[1:-1] + (tupla_usuarios[0],)

# Exibir tupla final após a troca
print("Tupla após troca de posições:", tupla_usuarios)
