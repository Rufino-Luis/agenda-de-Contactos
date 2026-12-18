import os
import time

def menu_principal():
	print("*" * 20, "Agenda de Contacto", "*" * 20)
	print("1 - Adicionar Contacto (add contact)\n2 - Lista Contacto (list contact)\n3 - Pesquisar Contacto (seach contact)\n4 - Apagar Contacto (delet contact)\n5 - Editar Contacto (Edit contact)")
	print("0 - Sair (logout)\n")

def carregar_sistema():
	barra = ' '

	for count in range(51):
		os.system("clear")
		print(f' ' * 12, "Caregando Agenda de Contactos")
		print(f'{count * 2}%[',f'{barra }' * count,' ' * (49 - count), ']')
		time.sleep(1)
		barra = '='