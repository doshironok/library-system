from library import Library


def main():
    lib = Library()
    print("Добро пожаловать в информационную систему 'Библиотека'!\n\nНиже представлены команды, которые данная система может выполнить.")

    while True:
        print("\nМеню:")
        print("1. Добавить книгу")
        print("2. Удалить книгу")
        print("3. Зарегистрировать читателя")
        print("4. Выдать книгу")
        print("5. Вернуть книгу")
        print("6. Показать все книги")
        print("7. Показать читателей")
        print("8. Показать выданные книги")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            title = input("Название книги: ")
            author = input("Автор: ")
            isbn = input("ISBN: ")
            lib.add_book(title, author, isbn)

        elif choice == "2":
            isbn = input("ISBN книги для удаления: ")
            lib.remove_book(isbn)

        elif choice == "3":
            rid = input("ID читателя: ")
            name = input("Имя читателя: ")
            lib.register_reader(rid, name)

        elif choice == "4":
            isbn = input("ISBN книги: ")
            rid = input("ID читателя: ")
            lib.issue_book(isbn, rid)

        elif choice == "5":
            isbn = input("ISBN книги для возврата: ")
            lib.return_book(isbn)

        elif choice == "6":
            lib.list_books()

        elif choice == "7":
            lib.list_readers()

        elif choice == "8":
            lib.list_borrowed()

        elif choice == "0":
            print("Выход из системы.")
            break

        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()