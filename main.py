from ak_mapbook_lib.model import users

from ak_mapbook_lib.controler import read_users, add_user, remove_user, update_user, update_user_post

def main():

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

if __name__ == "__main__":
    main()