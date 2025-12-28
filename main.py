from Functions import *

if __name__ == '__main__':
    Conn, Cur = DB_Connection()
    Successful_bool = False

    while not Successful_bool:
        # Получаем ввод пользователя
        user_name = input('Enter your username: ')
        user_pas = input('Enter your password: ')

        # Получаем Cur, Conn.
        result = Reg_Log(Cur, Conn, user_name, user_pas)

        # Ответ
        Successful_bool = Successful(result)
        PrintResult(result, user_name)