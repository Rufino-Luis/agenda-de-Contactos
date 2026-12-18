from modulos.interface import menu_principal
from modulos.contactos import *


def main():
	contactos = []

	while True:
		limpar_tela()
		try:
			menu_principal()
			op = int(input("search >> "))
		except:
			print("\033[31mEError\033[0m")
		else:
			if not 0  <= op <= 5:
				print("Error >> Opcao invalida.")
			if op == 1:
				limpar_tela()
				print("*" * 20, "Agenda de Contacto", "*" * 20)
				add_contactos(contactos)
			elif op == 2:
				limpar_tela()
				print("*" * 20, "Agenda de Contacto", "*" * 20)
				print("Lista de todos os contactos salvos.\n")
				listar_contactos(contactos)

				while True:
					op = input("Retroceder (R) >> ")
					if op.upper() == 'R':
						break
					print("Digite o caracter R ou r para voltar.")
			elif op == 3:
				limpar_tela()
				print("*" * 20, "Agenda de Contacto", "*" * 20)
				pesquisar_contactos(contactos)

				while True:
					op = input("Retroceder (R) >> ")
					if op.upper() == 'R':
						break
					print("Digite o caracter R ou r para voltar.")
			elif op == 4:
				limpar_tela()
				print("*" * 20, "Agenda de Contacto", "*" * 20)
				apagar_contactos(contactos)
			elif op == 5:
				editar_contactos(contactos)
			elif op == 0:
				break


if __name__ == "__main__":
	main()
