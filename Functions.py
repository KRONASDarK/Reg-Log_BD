from passlib.hash import pbkdf2_sha256
import psycopg2 as sql


# Параметры подключения к БД
DB_PARAMS = {
    'database': 'Users',
    'user': 'postgres',
    'password': '...'
}

# Подключение к БД
def DB_Connection():
    try:
        # Подключаемся к базе данных
        connection = sql.connect(**DB_PARAMS)
    except Exception as e:
        return f'Ошибка подключения к базе данных: {e}'
    else:
        # Курсор для выполнения запросов
        cursor = connection.cursor()

        return connection, cursor

# Хеширование пароля для защиты в БД
def hash_password(password):
    """Хэшируем пароль"""
    return pbkdf2_sha256.hash(password)

# Проверка на соответствие пароля при логировании
def verify_password(stored_hash, provided_password):
    """Проверяем введенный пароль против хранимого хэша"""
    return pbkdf2_sha256.verify(provided_password, stored_hash)

# Сама логика регистрации или авторизации
def Reg_Log(cur, conn, user_name, user_pas):
    # Определяем режим: регистрация или вход
    register_mode = input('Do you want to register or log in? (r/l): ').strip().lower()

    if register_mode == 'l':
        # Проверяем наличие пользователя в базе
        cur.execute("SELECT id, name, password_hash FROM Users WHERE name=%s", (user_name,))
        result = cur.fetchone()

        if result is not None:
            hashed_passwd = result[2]

            if result[1] == user_name:
                print(result[1])
                # Проверяем совпадение пароля
                if verify_password(hashed_passwd, user_pas):
                    return 'Login successful'
                else:
                    return 'Incorrect password'
            else:
                return 'Incorrect user_name'
        else:
            return 'User does not exist'

    elif register_mode == 'r':
        # Хэшируем новый пароль
        hashed_pwd = hash_password(user_pas)

        # Добавляем нового пользователя
        cur.execute("INSERT INTO Users(name, password_hash) VALUES (%s, %s)", (user_name, hashed_pwd))
        conn.commit()
        print("Registration successful.")
        return "Registration successful"

    else:
        print("Invalid option selected.")
        return "Invalid option selected."

# Вывод результата регистрации или авторизации.
def PrintResult(result, user_name):
    if result == 'User does not exist':
        print()
        print("User does not exist.")
        print()
    elif result == 'Incorrect password' or result == 'Incorrect user_name':
        print()
        print("Incorrect password or username.")
        print()
    else:
        print()
        print("Login successful.")
        print(f'Hello, {user_name}!')

# Смена Bool переменной в зависимости от результата
def Successful(result):
    result_bool = False
    if result == 'User does not exist':
        result_bool = False
    elif result == 'Incorrect password' or result == 'Incorrect user_name':
        result_bool = False
    elif result == 'Login successful':
        result_bool = True
    return result_bool