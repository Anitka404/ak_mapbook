# Definicja prostej struktury danych obejmującej przykładowego użytkownika
from random import choice

users = [
    {'name': "Artur", 'location': "Łomża",
     'posts': ["Sprzedam mercedesa", "Kupię skrzynię biegów", "Kto dzisiaj idzie biegać?"]},
    {'name': "Daniel", 'location': "Legionowo",
     'posts': ["Mój kod nie działa, pomocy!!!"]},
    {'name': "Kamil", 'location': "Ciechanów",
     'posts': ["Czy ktoś już zrobił sprawozdanie z PPyth?"]},

]


def read_users(users_data: list) -> None:
    for user in users_data:
        print(f"Twój znajomy {user['name']} z miejscowości {user['location']} opublikował post {user['posts'][-1]}")


def add_user(users_data: list) -> None:
    users_data.append({'name': input("Podaj imię użytkownika: "), 'location': input("Miasto: "),
                       'posts': ["Dołączono do znajomych"]})


def remove_user(users_data: list) -> None:
    user_to_remove = input("Podaj imię znajomego do usunięcia: ")
    for user in users:
        if user["name"] == user_to_remove:
            users.remove(user)

def update_user(users_data: list) -> None:
    user_to_update = input("Podaj imię znajomego do usunięcia: ")
    for user in users:
        if user["name"] == user_to_update:
            user['name'] = input("Wprowadź nowe imię użytkownika: ")
            user['locstion'] = input("Wprowadź nowe miasto: ")

def update_user_post(users_data: list) -> None:
    user_to_update = input("Podaj imię znajomego do usunięcia: ")
    for user in users:
        if user["name"] == user_to_update:
            user['posts'].append(input("Co słychać? "))

while True:
    print("========MENU========")
    print("0 - Zakończ program")
    print("1 - Wyświetlani listy znajomych")
    print("2 - Dodawanie znajomego")
    print("3 - Usuwanie znajomego")
    print("4 - Edycja znajomego")
    print("5 -Update postów")
    choice= input("Wybierz opcję w MENU: ")
    print(f'Wybierz opcję {choice}')

    if choice == "0":
        break
    if choice == "1":
        read_users(users)
    if choice == "2":
        add_user(users)
    if choice == "3":
        remove_user(users)
    if choice == "4":
        update_user(users)
    if choice == "5":
        update_user_post(users)