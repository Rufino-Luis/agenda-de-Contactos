import os
import json


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def carregar_arquivo(contactos):
	with open("contactos.json", "w", encoding="utf8") as arquivos:
		json.dump(contactos, arquivos, indent=4, ensure_ascii=False)


def formulario(contactos):
	if not os.path.exists("contactos.json"):
		carregar_arquivo(contactos)

	while True:
		try:
			with open("contactos.json", "r", encoding="utf8") as arquivos:
				contactos = json.load(arquivos)
			
			dados = dict()
			dados['nome'] = str(input("Nome: ")).strip()
			dados['telefone'] = int(input("Tel (+244): "))
			dados['e_mail'] = str(input("e-mail: ")).strip()
		except:
			print("\033[31mError\33[0m")
		else:
			if dados['nome'] == "" or dados['telefone']  <= 0:
				print("\nPreencha os campos obrigatorio.")
				continue
			contactos.append(dados.copy())

			with open("contactos.json", "w", encoding="utf8") as arquivos:
				json.dump(contactos, arquivos, indent=4, ensure_ascii=False)
		
			print("\nCadastro feito com sucesso.")
			op = str(input("\nDeseja adicionar outro contacto (S/N): "))
			
			if op.upper() == 'S':
				continue
			elif op.upper() == 'N':
				return


def add_contactos(contactos):
    formulario(contactos)


def listar_contactos(contactos):
	with open("contactos.json", "r", encoding="utf8") as arquivos:
		contactos = json.load(arquivos)

	if not contactos:
		print("\nNao existe contacto Salvos.")
	for dados in contactos:
		print(f'Nome: {dados['nome']} -> ', f'Tel: (+244) {dados['telefone']} -> ', f'E_mail : {dados['e_mail']}')
    

def pesquisar_contactos(contactos):
	resultado = []

	with open("contactos.json", "r", encoding="utf8") as arquivos:
		contactos = json.load(arquivos)
	
	pesquisa = str(input("Nome: ")).strip()

	for dados in contactos:
		if pesquisa in dados['nome']:
			resultado.append(dados)
	if not resultado:
		print("Nenhum contacto encontrado.")
	else:
		print("Contactos encontrados.\n")
		for dados in resultado:
			print(f'Nome: {dados['nome']} -> ', f'Tel: (+244) {dados['telefone']} -> ', f'E_mail : {dados['e_mail']}')


def apagar_contactos(contactos):
	while True:
		estado = False

		with open("contactos.json", "r", encoding="utf8") as arquivos:
			contactos = json.load(arquivos)

		pesquisa = input("Nome ou contacto >> ").strip()

		for dados in contactos:
			if pesquisa == dados['nome'] or pesquisa == dados['telefone']:
				contactos.remove(dados)
				estado = True
		if not estado:
			print("Contacto nao existe.") 
		else:
			with open("contactos.json", "w", encoding="utf8") as arquivos:
				json.dump(contactos, arquivos, indent=4, ensure_ascii=False)

			print("Contacto eliminado com sucesso.")
		op = str(input("\nDeseja apagar outro contacto (S/N): "))
			
		if op.upper() == 'S':
			continue
		elif op.upper() == 'N':
			return


def editar_contactos(contactos):
	while True:
		estado = True
		resultado = []

		with open("contactos.json", "r", encoding="utf8") as arquivos:
			contactos = json.load(arquivos)

		pesquisa = str(input("Nome ou Telefone: ")).strip()

		for dados in contactos:
			if dados['nome'] == pesquisa or dados['telefone'] == pesquisa:
				resultado.append(dados)

		if not resultado:
			print("Contacto nao encontrado.")
		else:
			editar = input("O que vai editar (Nome, Telefone, E-mail): ").lower()

			for dados in resultado:
				if editar == "nome":
					dados['nome'] = str(input('Nome: '))
				elif editar ==  "telefone":
					dados['telefone'] = int(input("Telefone: "))
				elif editar == "e-mail":
					dados['e_mail'] = str(input("E-mail"))
				else:
					estado = False
					print("Opcao invalida.")
			if estado:
				contactos.append(resultado[0])
				with open("contactos.json", "w", encoding="utf8") as arquivos:
					json.dump(contactos, arquivos, indent=4, ensure_ascii=False)
				print("Alteracao feita com sucesso.")
		op = str(input("\nDeseja editar outro contacto (S/N): "))

		if op.upper() == 'S':
			continue
		elif op.upper() == 'N':
			return