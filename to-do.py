import os
import json 

try:
	with open('tasks.json') as file:
		todo = json.load(file)
except FileNotFoundError:
	todo = []
	with open('tasks.json', 'w') as file:
		json.dump(todo, file, indent=4)

def display():
	for i in range(len(todo)):
		print(f"{i+1}. {todo[i]['name']} {todo[i]['status']}")

def add_task():
	os.system('cls')

	task = input('Enter task: ').strip()
	os.system('cls')

	if not task:
		os.system('cls')
		print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
		print('Empty Task. Please Enter something.')
		print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
	else:
		todo.append({'name' : task, 'status' : '[]'})

def modify_task():
	if not todo:
		os.system('cls')
		print('XXXXXXXX')
		print('No Tasks')
		print('XXXXXXXX')
	else:

		os.system('cls')

		print('############################################')
		display()
		print('############################################')

		try:
			modify_no = int(input('Enter task no you want to modify: '))
		except ValueError:
			os.system('cls')
			print('XXXXXXXXXXXXX')
			print('Invalid Input')
			print('XXXXXXXXXXXXX')
			return

		if 1 <= modify_no <= len(todo):

			modify_task = input('Enter new task: ').strip()

			if not modify_task:
				os.system('cls')
				print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
				print('Empty Task. Please Enter something.')
				print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
			else:
				todo[modify_no-1]['name'] = modify_task

		else:
			os.system('cls')
			print('XXXXXXXXXXXXXXXXXXXXXXXXXXX')
			print('The task no is not present.')
			print('XXXXXXXXXXXXXXXXXXXXXXXXXXX')

def delete_task():
	if not todo:
		os.system('cls')
		print('XXXXXXXX')
		print('No Tasks')
		print('XXXXXXXX')
	else:

		os.system('cls')

		print('############################################')
		display()
		print('############################################')

		print('1. Delete all tasks')
		print('2. Delete single task')
		print('3. Exit')

		try:
			delete_operation = int(input('Enter delete operation: '))
		except ValueError:
			os.system('cls')
			print('XXXXXXXXXXXXX')
			print('Invalid Input')
			print('XXXXXXXXXXXXX')
			return

		if delete_operation == 1:

			delete_all = input('Do you want to delete all tasks? (y/n): ').strip().lower()

			if delete_all == 'y':
				todo.clear()
			elif delete_all == 'n':
				os.system('cls')
				print('XXXXXXXXXXXXXXXXXX')
				print('Deletion Cancelled')
				print('XXXXXXXXXXXXXXXXXX')
			else:
				os.system('cls')
				print('XXXXXXXXXXXXX')
				print('Invalid Input')
				print('XXXXXXXXXXXXX')


		elif delete_operation == 2:
			
			try:
				delete_no = int(input('Enter no you want to delete: '))
			except ValueError:
				os.system('cls')
				print('XXXXXXXXXXXXX')
				print('Invalid Input')
				print('XXXXXXXXXXXXX')
				return

			sure = input('Are you sure you want to delete the task? (y/n): ').strip().lower()
				
			if sure == 'y':

				if delete_no in range(1, len(todo)+1):
					del todo[delete_no-1]
				else:
					os.system('cls')
					print('XXXXXXXXXXXXXXXXXXXXXXXXXXX')
					print('The task no is not present.')
					print('XXXXXXXXXXXXXXXXXXXXXXXXXXX')

			elif sure == 'n':
				os.system('cls')	
			else:
				os.system('cls')
				print('XXXXXXXXXXXXX')
				print('Invalid Input')
				print('XXXXXXXXXXXXX')

		elif delete_operation == 3:
				os.system('cls')
		else:
			os.system('cls')
			print('XXXXXXXXXXXXX')
			print('Invalid Input')
			print('XXXXXXXXXXXXX')

def view_task():
	if not todo:
		os.system('cls')
		print('XXXXXXXX')
		print('No Tasks')
		print('XXXXXXXX')

	else:

		while True:

			os.system('cls')

			print('############################################')
			display()
			print('############################################')

			print('======================')
			print('1. Checklist tasks')
			print('2. Cross tasks')
			print('3. Exit')
			print('======================')

			try:
				print('--------------------------------------')
				operation = int(input('Enter operation you want to perform: '))
				print('--------------------------------------')
			except ValueError:
				os.system('cls')
				print('XXXXXXXXXXXXX')
				print('Invalid Input')
				print('XXXXXXXXXXXXX')
				continue

			if operation == 1:

				try:
					check = int(input('Enter no you want to check: '))
				except ValueError:
					os.system('cls')
					print('XXXXXXXXXXXXX')
					print('Invalid Input')
					print('XXXXXXXXXXXXX')
					continue

				if check in range(1,len(todo)+1):
					todo[check-1]['status'] = f'[completed]'
				else:
					os.system('cls')
					print('XXXXXXXXXXXXX')
					print('Invalid Input')
					print('XXXXXXXXXXXXX')

			elif operation == 2:

				try:
					cross_tick = int(input('Enter no you want to cross_tick: '))
				except ValueError:
					os.system('cls')
					print('XXXXXXXXXXXXX')
					print('Invalid Input')
					print('XXXXXXXXXXXXX')
					continue

				if cross_tick in range(1,len(todo)+1):
					todo[cross_tick-1]['status'] = f'[pending]'
				else:
					os.system('cls')
					print('XXXXXXXXXXXXX')
					print('Invalid Input')
					print('XXXXXXXXXXXXX')

			elif operation == 3:
				os.system('cls')
				break
			else:
				os.system('cls')
				print('XXXXXXXXXXXX')
				print('Wrong choice')
				print('XXXXXXXXXXXX')

def save_task():
	with open('tasks.json', 'w') as file:
		json.dump(todo, file, indent=4)

os.system('cls')

while True: 

	print()
	print('*****************')
	print('1. Add Task')
	print('2. Modify Task')
	print('3. Delete Task')
	print('4. View Tasks')
	print('5. Exit')
	print('*****************')
	print()

	try:
		mode = int(input('Enter Mode: '))
	except ValueError:
			os.system('cls')
			print('XXXXXXXXXXXXX')
			print('Invalid Input')
			print('XXXXXXXXXXXXX')
			continue
		
	if mode == 1:
		add_task()
		save_task()
	elif mode == 2:
		modify_task()
		save_task()
	elif mode == 3:
		delete_task()
		save_task()
	elif mode == 4:
		view_task()
		save_task()
	elif mode == 5:
		os.system('cls')
		print('XXXXXXXXXXXXXX')
		print('Program Exited')
		print('XXXXXXXXXXXXXX')
		break
	else:
		os.system('cls')
		print('XXXXXXXXXXXX')
		print('Wrong Choice')
		print('XXXXXXXXXXXX')

save_task()