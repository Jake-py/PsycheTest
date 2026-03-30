SUPPORTED_LANGUAGES = ('ru', 'uz', 'en')
DEFAULT_LANGUAGE = 'ru'

TRANSLATIONS = {
    'brand': {'ru': 'PsycheTest', 'uz': 'PsycheTest', 'en': 'PsycheTest'},
    'nav_dashboard': {'ru': 'Панель', 'uz': 'Panel', 'en': 'Dashboard'},
    'nav_login': {'ru': 'Вход', 'uz': 'Kirish', 'en': 'Login'},
    'nav_register': {'ru': 'Регистрация', 'uz': "Ro'yxatdan o'tish", 'en': 'Register'},
    'nav_logout': {'ru': 'Выйти', 'uz': 'Chiqish', 'en': 'Logout'},
    'theme_toggle': {'ru': 'Переключить тему', 'uz': 'Mavzuni almashtirish', 'en': 'Toggle theme'},
    'language': {'ru': 'Язык', 'uz': 'Til', 'en': 'Language'},
    'lang_ru': {'ru': 'Русский', 'uz': 'Ruscha', 'en': 'Russian'},
    'lang_uz': {'ru': 'Узбекский', 'uz': "O'zbekcha", 'en': 'Uzbek'},
    'lang_en': {'ru': 'Английский', 'uz': 'Inglizcha', 'en': 'English'},
    'home_badge': {
        'ru': 'Платформа психологических опросов',
        'uz': 'Psixologik so‘rovlar platformasi',
        'en': 'Psychological survey platform',
    },
    'home_title': {
        'ru': 'Проверим только это: \nОпасный \nили \nНе опасный :)',
        'uz': 'Kirish va ro‘yxatdan o‘tish bitta sokin ekranda',
        'en': 'Login and registration in one calm screen',
    },
    'home_text': {
        'ru': 'Выберите нужное действие и продолжайте работу в системе без лишних пояснений и перегруженного стартового экрана.',
        'uz': 'Kerakli amalni tanlang va ortiqcha izohlarsiz tizimda ishlashni davom ettiring.',
        'en': 'Choose the needed action and continue working in the system without extra explanations or a cluttered start screen.',
    },
    'login_title': {'ru': 'Вход в систему', 'uz': 'Tizimga kirish', 'en': 'Sign in'},
    'login_subtitle': {
        'ru': 'Введите логин и пароль, чтобы продолжить работу.',
        'uz': 'Davom etish uchun login va parolni kiriting.',
        'en': 'Enter your username and password to continue.',
    },
    'login_submit': {'ru': 'Войти', 'uz': 'Kirish', 'en': 'Sign in'},
    'login_no_account': {'ru': 'Нет аккаунта?', 'uz': 'Akkaunt yo‘qmi?', 'en': "Don't have an account?"},
    'register_title': {'ru': 'Регистрация', 'uz': "Ro'yxatdan o'tish", 'en': 'Registration'},
    'register_subtitle': {
        'ru': 'Создайте студенческий аккаунт и сразу перейдите в личный кабинет.',
        'uz': 'Talaba akkauntini yarating va darhol shaxsiy kabinetga o‘ting.',
        'en': 'Create a student account and go straight to your dashboard.',
    },
    'register_submit': {'ru': 'Зарегистрироваться', 'uz': "Ro'yxatdan o'tish", 'en': 'Register'},
    'register_have_account': {'ru': 'Уже есть аккаунт?', 'uz': 'Akkauntingiz bormi?', 'en': 'Already have an account?'},
    'admin_title': {'ru': 'Управление пользователями', 'uz': 'Foydalanuvchilar boshqaruvi', 'en': 'User management'},
    'admin_sidebar_title': {'ru': 'Структура обучения', 'uz': "Ta'lim tuzilmasi", 'en': 'Academic structure'},
    'add_department': {'ru': 'Добавить кафедру', 'uz': 'Kafedra qo‘shish', 'en': 'Add department'},
    'add_group': {'ru': 'Добавить группу', 'uz': 'Guruh qo‘shish', 'en': 'Add group'},
    'department': {'ru': 'Кафедра', 'uz': 'Kafedra', 'en': 'Department'},
    'group': {'ru': 'Группа', 'uz': 'Guruh', 'en': 'Group'},
    'course': {'ru': 'Курс', 'uz': 'Kurs', 'en': 'Course'},
    'students': {'ru': 'Студенты', 'uz': 'Talabalar', 'en': 'Students'},
    'save': {'ru': 'Сохранить', 'uz': 'Saqlash', 'en': 'Save'},
    'psych_dashboard': {'ru': 'Кабинет психолога', 'uz': 'Psixolog kabineti', 'en': 'Psychologist dashboard'},
    'create_survey': {'ru': 'Создать опрос', 'uz': "So'rov yaratish", 'en': 'Create survey'},
    'view_stats': {'ru': 'Статистика', 'uz': 'Statistika', 'en': 'Statistics'},
    'your_surveys': {'ru': 'Ваши опросы', 'uz': "Sizning so'rovlaringiz", 'en': 'Your surveys'},
    'assigned_groups': {'ru': 'Доступные группы', 'uz': 'Mavjud guruhlar', 'en': 'Available groups'},
    'no_surveys': {'ru': 'Пока нет опросов.', 'uz': "Hozircha so'rovlar yo'q.", 'en': 'No surveys yet.'},
    'survey_builder_title': {'ru': 'Конструктор опроса', 'uz': 'So‘rov konstruktori', 'en': 'Survey builder'},
    'survey_builder_text': {
        'ru': 'Сначала заполните общую информацию, затем добавляйте вопросы и варианты ответов.',
        'uz': 'Avval umumiy ma’lumotni to‘ldiring, keyin savollar va variantlarni qo‘shing.',
        'en': 'Fill in general information first, then add questions and answer options.',
    },
    'survey_questions': {'ru': 'Вопросы', 'uz': 'Savollar', 'en': 'Questions'},
    'add_question': {'ru': 'Добавить опрос', 'uz': "Savol qo'shish", 'en': 'Add question'},
    'option_text': {'ru': 'Вариант ответа', 'uz': 'Javob varianti', 'en': 'Answer option'},
    'score': {'ru': 'Баллы', 'uz': 'Ball', 'en': 'Score'},
    'add_option': {'ru': 'Добавить вариант', 'uz': 'Variant qo‘shish', 'en': 'Add option'},
    'remove_question': {'ru': 'Удалить вопрос', 'uz': 'Savolni o‘chirish', 'en': 'Remove question'},
    'remove_option': {'ru': 'Удалить вариант', 'uz': 'Variantni o‘chirish', 'en': 'Remove option'},
    'survey_statuses': {'ru': 'Статусы результата', 'uz': 'Natija holatlari', 'en': 'Result statuses'},
    'status_low': {'ru': 'Не здоров', 'uz': 'Sog‘lom emas', 'en': 'Unhealthy'},
    'status_medium': {'ru': 'Средний', 'uz': "O‘rtacha", 'en': 'Average'},
    'status_high': {'ru': 'Здоров', 'uz': 'Sog‘lom', 'en': 'Healthy'},
    'student_dashboard': {'ru': 'Кабинет студента', 'uz': 'Talaba kabineti', 'en': 'Student dashboard'},
    'available_surveys': {'ru': 'Доступные опросы', 'uz': "Mavjud so'rovlar", 'en': 'Available surveys'},
    'take_survey': {'ru': 'Пройти опрос', 'uz': "So'rovni topshirish", 'en': 'Take survey'},
    'completed': {'ru': 'Завершён', 'uz': 'Yakunlangan', 'en': 'Completed'},
    'no_available_surveys': {'ru': 'Для вашей группы пока нет опросов.', 'uz': "Guruhingiz uchun hozircha so'rov yo'q.", 'en': 'There are no surveys for your group yet.'},
    'submit_answers': {'ru': 'Отправить ответы', 'uz': 'Javoblarni yuborish', 'en': 'Submit answers'},
    'result': {'ru': 'Результат', 'uz': 'Natija', 'en': 'Result'},
    'survey_for_groups': {'ru': 'Отправить группам', 'uz': 'Guruhlarga yuborish', 'en': 'Assign to groups'},
    'username': {'ru': 'Логин', 'uz': 'Login', 'en': 'Username'},
    'email': {'ru': 'Email', 'uz': 'Email', 'en': 'Email'},
    'password': {'ru': 'Пароль', 'uz': 'Parol', 'en': 'Password'},
    'confirm_password': {'ru': 'Подтверждение пароля', 'uz': 'Parolni tasdiqlash', 'en': 'Confirm password'},
    'survey_name': {'ru': 'Название опроса', 'uz': "So'rov nomi", 'en': 'Survey title'},
    'survey_description': {'ru': 'Описание', 'uz': 'Tavsif', 'en': 'Description'},
    'question_text': {'ru': 'Текст вопроса', 'uz': 'Savol matni', 'en': 'Question text'},
    'status_label': {'ru': 'Подпись статуса', 'uz': 'Holat nomi', 'en': 'Status label'},
    'status_color': {'ru': 'Цвет статуса', 'uz': 'Holat rangi', 'en': 'Status color'},
    'users': {'ru': 'Пользователи', 'uz': 'Foydalanuvchilar', 'en': 'Users'},
    'role': {'ru': 'Роль', 'uz': 'Rol', 'en': 'Role'},
    'actions': {'ru': 'Действия', 'uz': 'Harakatlar', 'en': 'Actions'},
    'registration_success': {
        'ru': 'Регистрация прошла успешно. Вы вошли в систему.',
        'uz': 'Ro‘yxatdan o‘tish muvaffaqiyatli yakunlandi. Siz tizimga kirdingiz.',
        'en': 'Registration was successful. You are now signed in.',
    },
    'registration_invalid': {
        'ru': 'Не удалось завершить регистрацию. Проверьте заполненные поля.',
        'uz': "Ro'yxatdan o'tish amalga oshmadi. Maydonlarni tekshiring.",
        'en': 'Registration could not be completed. Please review the fields.',
    },
    'access_denied': {'ru': 'Доступ запрещён.', 'uz': 'Kirish taqiqlangan.', 'en': 'Access denied.'},
    'invalid_login': {
        'ru': 'Неверный логин или пароль. Проверьте данные и попробуйте снова.',
        'uz': "Login yoki parol noto'g'ri. Ma'lumotlarni tekshirib qayta urinib ko'ring.",
        'en': 'Incorrect username or password. Please check your details and try again.',
    },
    'inactive_account': {'ru': 'Этот аккаунт отключён.', 'uz': 'Bu akkaunt o‘chirilgan.', 'en': 'This account is inactive.'},
    'department_added': {'ru': 'Кафедра добавлена.', 'uz': 'Kafedra qo‘shildi.', 'en': 'Department added.'},
    'group_added': {'ru': 'Группа добавлена.', 'uz': 'Guruh qo‘shildi.', 'en': 'Group added.'},
    'survey_created': {'ru': 'Опрос создан.', 'uz': 'So‘rov yaratildi.', 'en': 'Survey created.'},
    'survey_saved_error': {
        'ru': 'Не удалось сохранить опрос. Проверьте вопросы и варианты.',
        'uz': "So'rovni saqlab bo'lmadi. Savollar va variantlarni tekshiring.",
        'en': 'Could not save the survey. Please review the questions and options.',
    },
    'survey_completed': {'ru': 'Опрос успешно отправлен.', 'uz': 'So‘rov muvaffaqiyatli yuborildi.', 'en': 'Survey submitted successfully.'},
    'question_required': {'ru': 'Добавьте хотя бы один вопрос.', 'uz': "Kamida bitta savol qo'shing.", 'en': 'Add at least one question.'},
    'group_tree_empty': {
        'ru': 'Пока нет кафедр и групп. Добавьте их справа.',
        'uz': "Hozircha kafedra va guruhlar yo'q. Ularni o'ng panelda qo'shing.",
        'en': 'There are no departments or groups yet. Add them in the sidebar.',
    },
}


def normalize_language(language_code):
    if language_code in SUPPORTED_LANGUAGES:
        return language_code
    return DEFAULT_LANGUAGE


def translate(key, language_code=None):
    language_code = normalize_language(language_code)
    values = TRANSLATIONS.get(key)
    if not values:
        return key
    return values.get(language_code) or values.get(DEFAULT_LANGUAGE) or key
