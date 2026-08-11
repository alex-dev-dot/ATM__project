from pathlib import Path
import json
from datetime import datetime

def main():
    path_main_folder = Path(__file__).resolve().parent / 'main data of atm'
    if not path_main_folder.exists():
        path_main_folder.mkdir(exist_ok=True)

    while True:
        choice = show_main_menu()
        if choice == '1':
            user_info, path_in_file = registration(path_main_folder)
            atm(user_info, path_in_file)

        elif choice == '2':
            try:
                user_info, path_in_file = logining(path_main_folder)
                atm(user_info, path_in_file)
            except ValueError:
                print('Enter a correct data!')
            except TypeError:
                print('Enter a correct data!')
        elif choice == '3':
            print('In process..')
        elif choice == '4':
            exit()

def time():
    time_now = datetime.now()
    current_time = time_now.strftime('%d.%m.%Y || %H:%M:%S')
    return current_time

def show_main_menu():
    print()
    print('='*15)
    print('MAIN MENU'.center(15))
    print('='*15)
    print()
    choice = input('1. Registration\n2. Log in\n3. Settings\n4. Exit\n\n> ')
    while choice not in ['1','2','3','4']:
        choice = input('Enter a correct number: ')
    return choice


def registration(path_main_folder):
    log = input('Create a your log name: ')
    while True:
        try:
            password = int(input('Create your password: '))
            while len(str(password)) != 4:
                try:
                    password = int(input('Enter password 4 numbers long only: '))
                except ValueError:
                    print('Enter a correct number!')
            password2 = input('Enter your password again to check: ')
            while password2 == password:
                password2 = input('Enter a correct password to check: ')
            break

        except ValueError:
            print('Enter a valid number!')
    path_in_folder = path_main_folder / f'{log}`s data'
    if not path_in_folder.exists():
        path_in_folder.mkdir(exist_ok=True)
    path_in_file = path_in_folder / 'data_and_operations.json'

    user_info = {
        'User_name': log,
        'PIN-code': password,
        'balance': 0,
        'history': []
    }
    return user_info, path_in_file


def logining(path_main_folder):
    user_name = input('Enter your user name\n> ')
    while True:
        try:
            pin_code = int(input('Enter your password\n> '))
            if len(str(pin_code)) == 4:
                break
            print('Password must de exactly 4 digits!')
        except ValueError:
            print('Enter a correct number!')

    found = False
    user_info = None
    path_in_file = None

    for path_stem in path_main_folder.iterdir():
        if path_stem.stem == f'{user_name}`s data':
            path_in_file = path_stem / 'data_and_operations.json'
            try:
                with open(path_in_file, 'r', encoding='utf-8') as file:
                    user_info = json.load(file)
                found = True
                break
            except FileNotFoundError:
                continue
            except json.JSONDecodeError:
                continue

    if not found:
        return None

    if user_name == user_info['User_name'] and pin_code == user_info['PIN-code']:
        return user_info, path_in_file
    else:
        print('No user with this data was found.\nPlease check the accuracy of the input data.')
        return None


def atm(user_info, path_in_file):
    print(f'Welcome to the system, {user_info['User_name']}!')
    while True:
        choice = show_menu()

        if choice == '1':
            deposit_money(path_in_file, user_info)

        elif choice == '2':
            withdraw_money(path_in_file, user_info)

        elif choice == '3':
            show_balance(user_info)

        elif choice == '4':
            show_history(user_info)

        elif choice == '5':
            show_deposits(user_info)

        elif choice == '6':
            show_withdraws(user_info)

        elif choice == '7':
            save_history(path_in_file, user_info)
            break

def show_menu():
    print()
    print('=' * 15)
    print('ATM'.center(15))
    print('=' * 15)
    print()
    choice = input('1. Deposit_money\n2. Withdraw_money\n3. Show_balance\n4. History of operations\n5. Deposits history\n6. Withdraw history\n7. Exit\n\n> ')
    while choice not in ['1', '2', '3', '4', '5', '6', '7']:
        choice = input('Please enter number from 1 to 7: ')
    return choice


def deposit_money(path_in_file, user_info):
    print('[* * * | DEPOSIT | * * *]'.center(25))
    while True:
        try:
            amount = float(input('Enter the amount to deposit\n> '))
            if amount > 0:
                break
            print('Please, enter a positive number!')
        except ValueError:
            print('Please, enter a valid number!')
    current_time = time()

    user_info['history'].append({
        'operation': 'Deposit',
        'amount': amount,
        'time': current_time
    })
    user_info['balance'] += amount
    save_history(path_in_file, user_info)
    print()
    print(f'You successfully deposited {amount} units!')
    print()

def withdraw_money(path_in_file, user_info):
    if not user_info['history'] or user_info['balance'] == 0:
        print('No balance to Withdraws!')
    else:
        print('[* * * | WITHDRAW | * * *]'.center(25))
        while True:
            try:
                amount = float(input('Enter the amount to withdraw: '))
                if 0 < amount <= user_info['balance']:
                    break
                print('Enter a correct number!')
            except ValueError:
                print('Enter a valid number!')

        current_time = time()
        user_info['history'].append({
            'operation': 'Withdraw',
            'amount': amount,
            'time': current_time
        })
        user_info['balance'] -= amount
        save_history(path_in_file, user_info)
        print()
        print(f'You successfully withdraw {amount} units!')
        print()

def show_balance(user_info):
    print('='*30)
    print(f'Your balance is {user_info['balance']}.'.center(30))
    print('='*30)

def show_history(user_info):
    if not user_info['history']:
        print('There are no operations to view!')
    else:
        print()
        for index, operations in enumerate(user_info['history'],start=1):
            print(f'({index}) Operation: {operations['operation']}\n    Amount: {operations['amount']}\n    {operations['time']}')
        print()

def show_deposits(user_info):
    if not user_info['history']:
        print('No deposits to view!')
    else:
        print()
        found = False
        for index, deposits in enumerate(user_info['history'], start=1):
            if deposits['operation'] == 'Deposit':
                print(f'({index}) Operation: {deposits['operation']}\n    Amount: {deposits['amount']}\n    {deposits['time']}')
                found = True
        if not found:
            print('Deposits not found!')
        print()

def show_withdraws(user_info):
    if not user_info['history']:
        print('No withdraws to view!')
    else:
        print()
        found = False
        for index, withdraws in enumerate(user_info['history'], start=1):
            if withdraws['operation'] == 'Withdraw':
                print(f'({index}) Operation: {withdraws['operation']}\n    Amount: {withdraws['amount']}\n    {withdraws['time']}')
                found = True
        if not found:
            print('Withdraws not found!')
        print()

def save_history(path_in_file, user_info):
    with open(path_in_file, 'w', encoding='utf-8') as file:
        json.dump(user_info, file, ensure_ascii=False, indent=4)

main()










