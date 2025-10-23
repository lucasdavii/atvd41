# Validação de Login com While
# Permita que o usuário tente fazer login até digitar a senha correta ("1234").
#  Mostre uma mensagem de erro a cada tentativa incorreta.
senhac =int(1234)
while True:
    senha =int(input("digite a senha para fazer login:"))
    if senha == senhac:
        print("Login realizado.")
    else:
        print("Erro! Tente novamente.")

