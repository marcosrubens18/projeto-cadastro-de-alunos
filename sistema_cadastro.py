import os
import time

os.system ('cls')

alunos = []


def menu():

    print("----------------SISTEMA CADASTRO ALUNOS FATEC:--------------------")
    time.sleep (1)
    print("QUAL OPÇÃO DESEJA?: ")
    print("1. Adicionar aluno")
    print("2. Listar todos os alunos")
    print("3. Buscar aluno pelo nome")
    print("4. Remover aluno")
    print("5. Mostrar média geral das notas")
    print("6. Sair")
    opcao = int(input("DIGITE A OPÇÃO DESEJADA: "))
    return opcao

def cadastrar_aluno():
    
    nome = input("DIGITE O PRIMEIRO NOME DO ALUNO: ")
    idade = int(input("DIGITE A IDADE DO ALUNO: "))
    curso = input("DIGITE O CURSO DO ALUNO: ")
    nota = float(input("DIGITE A NOTA DO ALUNO: "))

    aluno = {
        "nome": nome,
        "idade": idade,
        "curso": curso,
        "nota": nota
    }

    alunos.append(aluno)
    print(f"O Aluno: {nome}, foi cadastrado com suscesso")

def listar_alunos():
    print(alunos)

def buscar_aluno():
    busca = input("DIGITE O NOME DO ALUNO: ")

    for aluno in alunos:
        if aluno['nome'] == busca:
            print(f"Nome: {aluno['nome']} | Idade: {aluno['idade']} | Curso: {aluno['curso']} | Nota: {aluno['nota']}")
            return 

    print("Aluno não encontrado.")


def remover_aluno():
    busca = input("DIGITE O NOME DO ALUNO QUE DESEJA REMOVER: ").lower()

    for aluno in alunos:
        if aluno['nome'].lower() == busca:
            alunos.remove(aluno)
            print(f"Aluno {aluno['nome']} removido com sucesso!")
            return

    print("Aluno não encontrado.")

def media_geral():
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    total = 0
    for aluno in alunos:
        total += aluno['nota']

    media = total / len(alunos)
    print(f"Média geral da turma: {media:.2f}")

while True:
    opcao = menu()
    os.system ('cls')

    if opcao == 1:
        cadastrar_aluno()
    elif opcao == 2:
        listar_alunos()
    elif opcao == 3:
        buscar_aluno()
    elif opcao == 4:
        remover_aluno()
    elif opcao == 5:
        media_geral()
    elif opcao == 6:
        print("deslogando do sistema.....")
        time.sleep (1)
        os.system ('cls')
        print("usuario deslogado")
        time.sleep (1)
        os.system ('cls')
        break
    else:
        print("Opção invalida")

    input(" Pressione ENTER para continuar...")
    os.system ('cls')
