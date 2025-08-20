print("digite uma senha")
senha_correta = int(input())
print("confirme a senha")
senha = int(input())


while senha != senha_correta:
    print("confirme a senha:")
    senha = int(input())
    if senha != senha_correta:
        print ("criar nova senha?")
        sim_nao = input()
    if sim_nao == "sim":
        print("Digite nova senha:")
        nova_senha = int(input())
     

print("acesso aprovado!")
    


