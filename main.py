import os
import asyncio
import random
import re
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

# ================= КОНФИГУРАЦИЯ =================
TOKEN = "8173862253:AAE5RZ5C4ceZYY5q_6JgV4y7oEAeQFgZVac"

# ВАЖНО: Вставьте сюда свой ID (ЦЕЛОЕ ЧИСЛО, без кавычек).
ADMIN_CHAT_ID = 5464679765  

# ВАШИ КОНТАКТЫ ДЛЯ КЛИЕНТОВ
ADMIN_PHONE = "+79788094132"
ADMIN_TG_USERNAME = "Seyd130"

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

# ================= БАЗА ДАННЫХ =================

# 500 услуг
SERVICES_500 = [
    "Репетитор по математике", "Репетитор по английскому", "Сантехник", "Электрик", "Мастер по ремонту",
    "Уборка квартиры", "Мойка окон", "Услуга грузчиков", "Перевозка грузов", "Такси",
    "Ремонт телефонов", "Ремонт ноутбуков", "Создание сайтов", "Настройка рекламы", "Дизайн интерьеров",
    "Парикмахер на дом", "Визажист", "Фотограф", "Видеограф", "Массажист",
    "Юрист", "Бухгалтер", "Переводчик", "Составление резюме", "Няня",
    "Репетитор по физике", "Репетитор по химии", "Репетитор по русскому", "Репетитор по истории",
    "Репетитор по биологии", "Репетитор по географии", "Репетитор по информатике", "Подготовка к ЕГЭ",
    "Подготовка к ОГЭ", "Монтаж кондиционеров", "Чистка кондиционеров", "Установка дверей",
    "Установка плинтусов", "Поклейка обоев", "Штукатурка стен", "Стяжка пола", "Укладка ламината",
    "Укладка плитки", "Ремонт мебели", "Сборка мебели", "Изготовление мебели на заказ",
    "Вывоз мусора", "Уборка после ремонта", "Химчистка ковров", "Химчистка мебели", "Уничтожение насекомых",
    "Консультация психолога", "Астролог", "Таролог", "Нумеролог", "Гороскоп",
    "Тренировки в зале", "Йога", "Пилатес", "Танцы", "Бокс",
    "Вязание на заказ", "Шитье", "Ремонт одежды", "Глажка белья", "Приготовление еды",
    "Торты на заказ", "Кейтеринг", "Бармен", "Официант", "Организация праздников",
    "Ведущий мероприятий", "Тамада", "Диджей", "Шоу-программа", "Фокусник",
    "Аквагрим", "Аренда костюмов", "Сувениры на заказ", "Гравировка", "Ремонт обуви",
    "Изготовление ключей", "Заточка ножей", "Ремонт часов", "Ремонт ювелирных изделий", "Клининг автомобилей",
    "Детейлинг авто", "Помощь на дороге", "Эвакуатор", "Шиномонтаж", "Ремонт автоэлектрики",
    "Автозапчасти", "Тюнинг авто", "Установка сигнализации", "Автомойка", "Полировка авто",
    "Сертификация товаров", "Юридическая проверка", "Регистрация фирмы", "Ликвидация фирмы",
    "Банковские услуги", "Страхование", "Недвижимость", "Аренда жилья", "Продажа жилья",
    "Риелтор", "Оценка имущества", "Консультация по кредитам", "Инвестиции", "Трейдинг",
    "Копирайтинг", "Рерайтинг", "Транскрибация", "Перевозка животных", "Выгул собак",
    "Передержка животных", "Груминг (стрижка животных)", "Ветеринар на дому", "Установка забора",
    "Благоустройство участка", "Садовник", "Ландшафтный дизайн", "Выгребные ямы", "Септики",
    "Кладка печи", "Каменщик", "Бетонные работы", "Армирование", "Вязание арматуры",
    "Кровельные работы", "Изоляция стен", "Утепление фасада", "Монтаж гипсокартона", "Потолки натяжные",
    "Потолки из гипсокартона", "Декоративная штукатурка", "Жидкие обои", "Покраска стен",
    "Установка розеток", "Замена проводки", "Освещение", "Умный дом", "Сварочные работы",
    "Резка металла", "Токарные работы", "Фрезерные работы", "3D печать", "Лазерная резка",
    "Плотник", "Столяр", "Мебельщик", "Ремонт мягкой мебели", "Перетяжка диванов",
    "Установка кухонь", "Ремонт кухни", "Встраивание технику", "Подключение бытовой техники",
    "Ремонт холодильников", "Ремонт стиральных машин", "Ремонт посудомоечных машин", "Ремонт духовок",
    "Ремонт микроволновок", "Ремонт телевизоров", "Ремонт принтеров", "Заправка картриджей",
    "Компьютерная помощь", "Установка Windows", "Установка программ", "Удаление вирусов",
    "Восстановление данных", "Настройка роутера", "Подключение интернета", "Мастер по наращиванию ресниц",
    "Мастер по маникюру", "Мастер по педикюру", "Татуаж", "Пирсинг", "Тату мастер",
    "Бровист", "Лешмейкер", "Стилист", "Имиджмейкер", "Шоппер",
    "Личный водитель", "Водитель для семей", "Перевозка детей", "Доставка еды", "Курьер на авто",
    "Курьер на велосипеде", "Курьер пешком", "Сборка заказов", "Упаковка грузов", "Маркировка товаров",
    "Мерчандайзер", "Промоутер", "Мистер хаус", "Хостес", "Администратор",
    "Оператор call-центра", "Менеджер по продажам", "SMM специалист", "Таргетолог", "Контент-мейкер",
    "Редактор видео", "Монтажер", "Звукорежиссер", "Диктор", "Актер озвучки",
    "Написание дипломных работ", "Написание курсовых", "Решение задач", "Репетитор по рисованию",
    "Репетитор по музыке", "Уроки вокала", "Уроки игры на гитаре", "Уроки игры на пианино",
    "Уроки игры на скрипке", "Уроки игры на барабанах", "Саксофонист", "Трубач", "Диджей",
    "Светооператор", "Звукооператор", "Организация концертов", "Букинг артистов", "Арт-директор",
    "Куратор выставок", "Экскурсовод", "Гид-переводчик", "Разработка курсов", "Проверка текстов",
    "Корректор", "Редактор", "Публицист", "Журналист", "Блогер",
    "Продюсер", "Скриптрайтер", "Сценарист", "Режиссер монтажа", "Режиссер",
    "Актер театра", "Актер кино", "Каскадер", "Дублер", "Статист",
    "Визажист на съемку", "Стилист на съемку", "Костюмер", "Гример", "Постановщик света",
    "Хореограф", "Балетмейстер", "Танцовщица", "Танцор", "Спортсмен",
    "Фитнес-инструктор", "Личный тренер", "Диетолог", "Нутрициолог", "Массажист спины",
    "Массажист общего массажа", "Массажист спортивного массажа", "Массажист лимфодренажа",
    "Массажист тайского массажа", "Массажист баночный", "Иглотерапевт", "Мануальный терапевт",
    "Остеопат", "Кинезиолог", "Врач ультразвуковой диагностики", "Медсестра на дом",
    "Уколы на дому", "Капельницы на дому", "Сдача анализов на дому", "Покупка лекарств",
    "Доставка лекарств", "Поиск редких лекарств", "Юридическая помощь при ДТП",
    "Помощь в ДТП", "Эвакуация авто", "Автоюрист", "Штрафы", "Возврат прав",
    "Регистрация авто", "Перерегистрация авто", "Выписка из ГИБДД", "Проверка авто по VIN",
    "Автооценка", "Выкуп авто", "Автоломбард", "Займ под залог авто", "Комиссионный авто магазин",
    "Автосалон", "Тест-драйв", "Подбор авто", "Автоброкер", "Перегон авто",
    "Кастомизация авто", "Тонировка авто", "Установка ксенона", "Установка ЛЭД",
    "Аксессуары для авто", "Автозвук", "Шумоизоляция", "Установка газобаллонного оборудования",
    "Обслуживание ГБО", "Ремонт иномарок", "Ремонт отечественных авто", "Ремонт ВАЗ",
    "Ремонт Газ", "Ремонт УАЗ", "Ремонт спецтехники", "Ремонт погрузчиков", "Ремонт экскаваторов"
]

# --- СПИСОК ИМЕН (ТОЛЬКО ИМЕНА, БЕЗ ФАМИЛИЙ) ---

# Мужские имена
NAMES_MALE = [
    # Русские
    "Александр", "Максим", "Артем", "Дмитрий", "Никита", "Иван", "Сергей", "Андрей", "Алексей", "Павел",
    "Владимир", "Юрий", "Игорь", "Роман", "Константин", "Виктор", "Олег", "Вадим", "Евгений", "Денис",
    "Илья", "Антон", "Валентин", "Михаил", "Вячеслав", "Станислав", "Григорий", "Валерий", "Эдуард",
    "Тимур", "Родион", "Артур", "Кирилл", "Матвей", "Ярослав", "Федор", "Даниил", "Макар", "Тимофей",
    "Владислав", "Егор", "Савелий", "Платон", "Арсений", "Мирослав", "Святослав", "Ян", "Леонид",
    "Борис", "Глеб", "Святополк", "Всеволод", "Мстислав", "Брячислав",
    # Крымскотатарские
    "Энвер", "Сервер", "Эдем", "Сейдамет", "Айдер", "Азиз", "Ислям", "Бекир", "Мустафа",
    "Ленур", "Рустем", "Наби", "Шавкет", "Ильяс", "Дилявер", "Алим", "Батал", "Дженгиз", "Усеин",
    "Эскендер", "Февзи", "Мамед", "Сейтвели", "Сейфула", "Якуб", "Осман", "Амет", "Нузрет", "Абдулла",
    "Ибраим", "Асан", "Смаил", "Салим", "Ризван", "Эмир", "Заур", "Руфат", "Иса", "Иосиф",
    "Яков", "Гавриил", "Степан", "Фирдус", "Толга", "Мурат", "Синавер", "Эрвин", "Тарывер", "Керим",
    "Дженгиз", "Сулейман", "Борис", "Глеб", "Святополк", "Всеволод", "Мстислав"
]

# Женские имена
NAMES_FEMALE = [
    # Русские
    "Виктория", "Елена", "Ольга", "Наталья", "Екатерина", "Мария", "Анна", "Анастасия", "Дарья", "Татьяна",
    "Светлана", "Ирина", "Юлия", "Оксана", "Елизавета", "Полина", "Алина", "Кристина", "Вероника", "София",
    "Алиса", "Милана", "Ева", "Василиса", "Маргарита", "Диана", "Ксения", "Яна", "Надежда", "Любовь",
    "Валентина", "Галина", "Лариса", "Тамара", "Нина", "Зоя", "Лидия", "Анжелика", "Евгения",
    # Крымскотатарские
    "Арифа", "Эльвира", "Гульнара", "Зарема", "Ленара", "Мерием", "Эмине", "Сафие", "Фатма", "Зере",
    "Айше", "Гюльчин", "Эльвина", "Зоре", "Анифе", "Муанавер", "Шефика", "Кериме", "Лиле", "Нурие",
    "Мелек", "Лейла", "Захиде", "Садие", "Рехиме", "Мерьем", "Фатиме", "Диляра", "Эльзара", "Гульшат",
    "Зухра", "Заремма", "Нигяр", "Перизат", "Эльдарэ", "Лияна", "Сезар"
]

# Описания для кнопок
SHORT_DESCRIPTIONS = [
    "Опытный мастер, 5+ лет",
    "Качественно и недорого",
    "Гарантия результата",
    "Быстро выезжаю",
    "Отличные отзывы",
    "Профессионал своего дела",
    "Работаю на совесть",
    "Соблюдаю сроки",
    "Люблю свою работу",
    "Без посредников"
]

def generate_fake_user():
    # Случайный пол
    gender = random.choice(["male", "female"])
    
    name = ""
    
    if gender == "male":
        name = random.choice(NAMES_MALE)
    else:
        name = random.choice(NAMES_FEMALE)
        
    short_desc = random.choice(SHORT_DESCRIPTIONS)
    long_desc = f"{short_desc}. Готов(а) выполнить работу качественно и в срок."
    
    # Возвращаем ТОЛЬКО имя и описания
    return name, short_desc, long_desc

# --- ИСПРАВЛЕННАЯ ЛОГИКА ПОИСКА УСЛУГ ---
def is_service_valid(user_input: str) -> bool:
    """
    Проверяет, есть ли введенные слова в списке услуг.
    Позволяет вводить "Уборка снега" (найдет "Уборка").
    Отсеивает мусор типа "ывпфозщфуыоп".
    """
    if not user_input or len(user_input.strip()) < 2:
        return False
        
    user_input_lower = user_input.lower().strip()
    
    # 1. Разбиваем ввод пользователя на слова
    user_words = re.findall(r'\w+', user_input_lower)
    
    # Если слов нет или только одно короткое слово-мусор - ошибка
    if not user_words:
        return False
        
    found_valid_word = False
    
    # 2. Проходим по словам пользователя
    for word in user_words:
        # Если слово короче 3 букв, скорее всего это предлог или ошибка, пропускаем
        if len(word) < 3:
            continue
            
        # Проверяем, содержится ли это слово в любой из услуг
        for service in SERVICES_500:
            if word in service.lower():
                found_valid_word = True
                break
        if found_valid_word:
            break
            
    # 3. Дополнительная защита: если ни одного слова из базы не найдено
    if not found_valid_word:
        # Проверяем на "бессмысленный набор символов" (слишком много согласных подряд, например)
        # Это простой эвристический метод
        vowels = set("аеёиоуыэюяaeiouy")
        consonants_only = True
        
        # Если в сообщении больше 3 символов, проверяем структуру
        if len(user_input_lower) > 3:
            for char in user_input_lower:
                if char.isalpha() and char in vowels:
                    consonants_only = False
                    break
            
            # Если нашлось только одно длинное слово без гласных (типа "впрлд"), это ошибка
            if len(user_words) == 1 and consonants_only:
                return False
        
        # Если подходящих слов в базе нет, считаем ввод неверным
        return False
        
    return True

def is_city_valid(city_input: str) -> bool:
    """
    Проверка города. 
    1. Должна быть хотя бы одна буква.
    2. Не должно быть только цифр.
    3. Проверка на 'мусор' (слишком короткое или повторение одного символа).
    """
    city_input = city_input.strip()
    if len(city_input) < 2:
        return False
    
    # Если нет букв - ошибка
    if not any(c.isalpha() for c in city_input):
        return False

    # Проверка на повторения одного символа (например, "ааааа", "11111")
    if len(city_input) > 2 and all(c == city_input[0] for c in city_input):
        return False

    # Проверка на отсутствие гласных (для кириллицы и латиницы)
    vowels = set("аеёиоуыэюяaeiouy")
    if not any(char in vowels for char in city_input.lower()):
        return False
        
    return True


# ================= МАШИНА СОСТОЯНИЙ =================
class Form(StatesGroup):
    waiting_for_service = State()
    waiting_for_city = State()
    viewing_performers = State()
    waiting_for_phone = State()


# ================= КЛАВИАТУРЫ =================

def get_main_keyboard():
    buttons = [
        [KeyboardButton(text="🔍 Начать поиск услуги")],
        [KeyboardButton(text="ℹ️ О боте")]
    ]
    keyboard = ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True, one_time_keyboard=False)
    return keyboard

def get_performer_list_keyboard(performers_data):
    buttons = []
    for i, (name, s_desc, _) in enumerate(performers_data):
        # Кнопка содержит только ИМЯ и описание
        btn_text = f"{i+1}. {name} ({s_desc})"
        buttons.append([InlineKeyboardButton(text=btn_text, callback_data=f"select_{i+1}")])
    
    buttons.append([InlineKeyboardButton(text="🔙 Назад", callback_data="back_to_search")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_contact_keyboard(performer_name: str):
    # Убрали кнопку "Написать", оставили только Телефон и Заказ звонка
    buttons = [
        [InlineKeyboardButton(text="📞 Показать номер телефона", callback_data="show_phone")],
        [InlineKeyboardButton(text=f"🔔 Заказать звонок от {performer_name}", callback_data="do_callback")],
        [InlineKeyboardButton(text="🔙 Вернуться к списку", callback_data="back_to_list")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


# ================= ХЕНДЛЕРЫ =================

@dp.message(CommandStart())
async def cmd_start(message: types.Message, state: FSMContext):
    await state.clear()
    text = (
        "👋 Добро пожаловать в сервис поиска специалистов!\n\n"
        "✨ Я помогу вам найти лучшего мастера для любой задачи.\n"
        "🤝 Вся база исполнителей проверена.\n"
        "📞 Быстрый контакт и честные цены.\n\n"
        "Нажмите кнопку ниже, чтобы начать поиск 🔽"
    )
    await message.answer(text, reply_markup=get_main_keyboard())

@dp.message(F.text == "ℹ️ О боте")
async def bot_info(message: types.Message):
    await message.answer(
        "🤖 **О нашем сервисе:**\n\n"
        "Мы помогаем находить проверенных исполнителей для любых услуг. "
        "В нашей базе более 500 востребованных услуг.\n\n"
        "💡 **Как это работает?**\n"
        "1️⃣ Вы вводите услугу.\n"
        "2️⃣ Вы выбираете город.\n"
        "3️⃣ Вы выбираете мастера из списка.\n"
        "4️⃣ Связываетесь с ним напрямую!",
        parse_mode="Markdown"
    )

@dp.message(F.text == "🔍 Начать поиск услуги")
async def start_search(message: types.Message, state: FSMContext):
    await state.set_state(Form.waiting_for_service)
    await message.answer(
        "🔍 **Шаг 1 из 3:** Введите название услуги, которую вы ищете.\n\n"
        "💡 *Например:* Сантехник, Репетитор, Уборка, Ремонт телефона...",
        parse_mode="Markdown"
    )

@dp.message(Form.waiting_for_service)
async def process_service(message: types.Message, state: FSMContext):
    service = message.text
    
    # --- ПРОВЕРКА ПО БАЗЕ УСЛУГ (Обновленная логика) ---
    if not is_service_valid(service):
        await message.answer(
            "❌ **Не удалось распознать услугу.**\n\n"
            "Пожалуйста, напишите корректное название услуги.\n"
            "Я понимаю запросы вроде 'Ремонт', 'Уборка', 'Сантехник'.\n"
            "Если вы пишете 'Уборка снега', я найду мастеров по уборке.\n\n"
            "Попробуйте еще раз:",
            parse_mode="Markdown"
        )
        return
    
    if len(service) > 50:
        service = service[:50] + "..."
        
    await state.update_data(service=service)
    await state.set_state(Form.waiting_for_city)
    
    await message.answer(
        f"✅ Принято! Ищем специалиста по: *{service}*\n\n"
        "🏙️ **Шаг 2 из 3:** Напишите ваш город, чтобы найти мастера поблизости.",
        parse_mode="Markdown"
    )

@dp.message(Form.waiting_for_city)
async def process_city(message: types.Message, state: FSMContext):
    city = message.text

    # --- ПРОВЕРКА ГОРОДА ---
    if not is_city_valid(city):
        await message.answer(
            "❌ **Некорректное название города.**\n\n"
            "Пожалуйста, напишите реальное название города буквами. "
            "Бессмысленные наборы символов не принимаются.\n\n"
            "Попробуйте еще раз:",
            parse_mode="Markdown"
        )
        return

    if len(city) > 30:
        city = city[:30] + "..."
        
    await state.update_data(city=city)
    
    # 1. Сообщение о поиске
    await message.answer("⏳ Отлично, сейчас ищем свободного исполнителя по вашим параметрам...")
    
    # 2. ЗАДЕРЖКА 12 СЕКУНД
    await asyncio.sleep(12)
    
    # 3. Генерируем ОДНОГО исполнителя
    performers_data = [generate_fake_user()]
    await state.update_data(performers=performers_data)
    
    await state.set_state(Form.viewing_performers)
    
    data = await state.get_data()
    service = data['service']
    
    text = (
        f"🏙️ *Город:* {city}\n"
        f"🔧 *Услуга:* {service}\n\n"
        f"👷‍♂️ **Подобрали для вас специалиста:**\n\n"
        f"⚡️ Выберите исполнителя из списка ниже, чтобы увидеть контакты и подробную информацию."
    )
    
    await message.answer(text, parse_mode="Markdown", reply_markup=get_performer_list_keyboard(performers_data))

# УБРАЛИ ФИЛЬТР СОСТОЯНИЯ, чтобы кнопки работали всегда
@dp.callback_query(F.data.startswith("select_"))
async def performer_selected(callback: types.CallbackQuery, state: FSMContext):
    try:
        idx = int(callback.data.split("_")[1]) - 1
        
        data = await state.get_data()
        performers = data.get('performers', [])
        
        if 0 <= idx < len(performers):
            p_name, s_desc, l_desc = performers[idx]
            
            text = (
                f"👤 **Профиль специалиста:**\n\n"
                f"🆔 *Имя:* {p_name}\n"
                f"💬 *О себе:* {l_desc}\n\n"
                f"⚡️ **Мастер свободен и готов приступить к работе прямо сейчас!**\n\n"
                f"👇 Выберите удобный способ связи ниже:"
            )
            
            await callback.message.edit_text(
                text=text,
                parse_mode="Markdown",
                reply_markup=get_contact_keyboard(p_name)
            )
        await callback.answer()
    except Exception as e:
        print(f"Ошибка при выборе исполнителя (игнорируем): {e}")

# УБРАЛИ ФИЛЬТР СОСТОЯНИЯ
@dp.callback_query(F.data == "show_phone")
async def show_phone_handler(callback: types.CallbackQuery):
    try:
        await callback.message.answer(
            f"📞 **Телефон мастера:**\n\n`{ADMIN_PHONE}`\n\n"
            f"📲 Нажмите на номер, чтобы позвонить через приложение или скопируйте его.",
            parse_mode="Markdown"
        )
        await callback.answer("Номер отправлен в чат", show_alert=True)
    except Exception as e:
        print(f"Ошибка при показе телефона (игнорируем): {e}")

# УБРАЛИ ФИЛЬТР СОСТОЯНИЯ
@dp.callback_query(F.data == "do_callback")
async def ask_for_phone(callback: types.CallbackQuery, state: FSMContext):
    try:
        # Переводим пользователя в состояние ожидания ввода телефона
        await state.set_state(Form.waiting_for_phone)
        
        # Отправляем сообщение с просьбой ввести номер (кнопки на старом сообщении остаются)
        await callback.message.answer(
            "📝 **Для заказа звонка укажите ваш номер телефона.**\n\n"
            "⚠️ В формате: +79780000000 или 89780000000 (минимум 11 цифр)",
            parse_mode="Markdown"
        )
        await callback.answer()
    except Exception as e:
        print(f"Ошибка при запросе телефона: {e}")

# НОВЫЙ ХЕНДЛЕР: Обработка ввода телефона с ВАЛИДАЦИЕЙ
@dp.message(Form.waiting_for_phone)
async def process_phone_input(message: types.Message, state: FSMContext):
    phone = message.text
    
    # 1. Убираем все, кроме цифр
    phone_digits = re.sub(r'\D', '', phone)
    
    # 2. Проверка длины: должно быть не меньше 11 цифр
    if len(phone_digits) < 11:
        await message.answer(
            "❌ **Номер телефона введен неверно.**\n\n"
            "Номер должен содержать минимум 11 цифр (код страны и номер).\n"
            "Пожалуйста, попробуйте еще раз:",
            parse_mode="Markdown"
        )
        return

    try:
        data = await state.get_data()
        service = data.get('service', 'Неизвестная услуга')
        city = data.get('city', 'Неизвестный город')
        user_name = message.from_user.full_name
        user_id = message.from_user.id
        user_link = f"@{message.from_user.username}" if message.from_user.username else "Нет юзернейма"
        
        # Формируем сообщение АДМИНУ с номером телефона
        admin_message = (
            f"🔔 **НОВАЯ ЗАЯВКА НА ЗВОНОК!**\n\n"
            f"👤 *Клиент:* {user_name} (ID: {user_id})\n"
            f"🔗 *Профиль TG:* {user_link}\n"
            f"📱 *Телефон клиента:* {phone}\n\n" 
            f"🔧 *Услуга:* {service}\n"
            f"🏙️ *Город:* {city}\n\n"
            f"👆 Свяжитесь с клиентом как можно скорее!"
        )
        
        # Отправка заявки админу
        try:
            if not isinstance(ADMIN_CHAT_ID, int):
                 print(f"ОШИБКА: ADMIN_CHAT_ID должен быть числом, а сейчас это: {type(ADMIN_CHAT_ID)}")
            else:
                await bot.send_message(ADMIN_CHAT_ID, admin_message, parse_mode="Markdown")
        except Exception as e:
            print(f"КРИТИЧЕСКАЯ ОШИБКА отправки админу: {e}")

        # Подтверждение пользователю
        await message.answer(
            "✅ **Ваша заявка принята!**\n\n"
            f"📞 Вы указали номер: {phone}\n"
            "🔔 Мастер скоро свяжется с вами по этому номеру.\n"
            "🕒 Обычно звонят в течение 10-15 минут.",
            parse_mode="Markdown"
        )
        
        # Возвращаемся в начало или сбрасываем состояние
        await state.clear()
        await message.answer("Нажмите /start, чтобы начать новый поиск.", reply_markup=get_main_keyboard())
        
    except Exception as e:
        print(f"Ошибка в обработке заявки: {e}")

# УБРАЛИ ФИЛЬТР СОСТОЯНИЯ
@dp.callback_query(F.data == "back_to_list")
async def back_to_list(callback: types.CallbackQuery, state: FSMContext):
    try:
        # Если мы были в режиме ввода телефона, возвращаемся к просмотру
        await state.set_state(Form.viewing_performers)
        
        data = await state.get_data()
        performers = data.get('performers', [])
        service = data.get('service', 'Услуга')
        city = data.get('city', 'Город')
        
        text = (
            f"🏙️ *Город:* {city}\n"
            f"🔧 *Услуга:* {service}\n\n"
            f"👷 **Найден исполнитель:**"
        )
        await callback.message.edit_text(text, parse_mode="Markdown", reply_markup=get_performer_list_keyboard(performers))
        await callback.answer()
    except Exception as e:
        print(f"Ошибка возврата к списку (игнорируем): {e}")

# УБРАЛИ ФИЛЬТР СОСТОЯНИЯ
@dp.callback_query(F.data == "back_to_search")
async def back_to_search(callback: types.CallbackQuery, state: FSMContext):
    try:
        await state.set_state(Form.waiting_for_service)
        await callback.message.delete()
        await callback.message.answer(
            "🔍 **Введите название услуги**, которую вы ищете.\n\n"
            "Примеры: *Репетитор, Сантехник, Ремонт телефона*...",
            parse_mode="Markdown"
        )
        await callback.answer()
    except Exception as e:
        print(f"Ошибка возврата к поиску (игнорируем): {e}")

# Обработка любых текстовых сообщений (Ловушка для некорректного ввода)
@dp.message()
async def handle_any_text(message: types.Message, state: FSMContext):
    current_state = await state.get_state()
    
    # Если мы в состоянии просмотра исполнителей, а пользователь пишет текст
    if current_state == Form.viewing_performers:
        await state.set_state(Form.waiting_for_service)
        await message.answer(
            "🔄 Похоже, вы хотите изменить параметры поиска.\n\n"
            "Пожалуйста, введите заново название услуги, которая вам нужна:"
        )
    # Если мы вообще не в состоянии (пользователь просто болтает)
    elif current_state is None:
        await state.set_state(Form.waiting_for_service)
        await message.answer(
            "Давайте найдем вам мастера! Введите название услуги:"
        )
    # Остальные состояния (waiting_for_service, waiting_for_city, waiting_for_phone) обрабатываются своими хендлерами

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")



