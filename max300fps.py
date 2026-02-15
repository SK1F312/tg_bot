from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, FSInputFile
import asyncio
import datetime
import pickle
import os
import random

# Токен вашего бота
API_TOKEN = '8557851713:AAEinPmoctYLRLGEkYNWJs5tB1t0DFqNnyk'

# Файл для хранения пользователей
USERS_FILE = 'users.pkl'
# Файл для хранения участников групп
GROUP_MEMBERS_FILE = 'group_members.pkl'

# Создаем бота и диспетчер
bot = Bot(token=API_TOKEN)
dp = Dispatcher()


# Загружаем пользователей из файла
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'rb') as f:
            return pickle.load(f)
    return set()


# Сохраняем пользователей в файл
def save_users(users):
    with open(USERS_FILE, 'wb') as f:
        pickle.dump(users, f)


# Загружаем участников групп
def load_group_members():
    if os.path.exists(GROUP_MEMBERS_FILE):
        with open(GROUP_MEMBERS_FILE, 'rb') as f:
            return pickle.load(f)
    return {}


# Сохраняем участников групп
def save_group_members(members):
    with open(GROUP_MEMBERS_FILE, 'wb') as f:
        pickle.dump(members, f)


users = load_users()
group_members = load_group_members()

# Клавиатура при старте
start_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🟢 Сайт проекта"), KeyboardButton(text="🟢 Discord Канал")],
        [KeyboardButton(text="🟢 Цены на привилегии")],
        [KeyboardButton(text="🟢 Администрация"), KeyboardButton(text="📜 Правила")],
        [KeyboardButton(text="🎮 Заходи на сервера"), KeyboardButton(text="🎲 Случайная игра")]
    ],
    resize_keyboard=True
)


# ==================== КОМАНДА START ====================
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    users.add(message.from_user.id)
    save_users(users)
    print(f"👤 Новый пользователь! Всего: {len(users)}")

    await message.answer(
        "👋 Добро пожаловать! Выберите команду из меню:",
        reply_markup=start_keyboard
    )


# ==================== КОМАНДА WEBSITE ====================
@dp.message(Command("website"))
async def cmd_website(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🟢 Перейти на сайт", url="https://max300fps.ru/")]
        ]
    )
    await message.answer(
        "🟢 *Наш сайт:*\nhttps://max300fps.ru/",
        parse_mode="Markdown",
        reply_markup=keyboard
    )


# ==================== КОМАНДА DS ====================
@dp.message(Command("ds"))
async def cmd_ds(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🟢 Присоединиться к Discord", url="https://discord.gg/3zV89HJM-")]
        ]
    )
    await message.answer(
        "🟢 *Наш Discord канал:*\nhttps://discord.gg/3zV89HJM-",
        parse_mode="Markdown",
        reply_markup=keyboard
    )


# ==================== КОМАНДА PRICES (с картинкой) ====================
@dp.message(Command("prices"))
async def cmd_prices(message: types.Message):
    image_path = os.path.join("icon", "vip.jpg")

    prices_text = """
🟢 *VIP:*\n
7 дней/60р\n
15 дней/100р\n
30 дней/150р\n
---\n
🟢 *VIP Premium:*\n
7 дней/80р\n
15 дней/150р\n
30 дней/250р\n
---\n
🟢 *Админ +:*\n
30 дней/1000р\n\n
    """

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🟢 Купить", url="https://max300fps.ru/store")]
        ]
    )

    if os.path.exists(image_path):
        photo = FSInputFile(image_path)
        await message.answer_photo(
            photo=photo,
            caption=prices_text,
            parse_mode="Markdown",
            reply_markup=keyboard
        )
    else:
        await message.answer(
            prices_text,
            parse_mode="Markdown",
            reply_markup=keyboard
        )


# ==================== КОМАНДА ADMINS ====================
@dp.message(Command("admins"))
async def cmd_admins(message: types.Message):
    await message.answer(
        "👮‍♂️ *Администрация проекта:*\n\n"
        "🟢 SK1F - Создатель\n"
        "🟢 Scary - Зам.Создателя\n"
        "------------------------------\n"
        "🟢 RAZKOR - Ст.Админ\n"
        "🟢 AkaName - Ст.Админ\n"
        "🟢 Psycho это ты? - Ст.Админ\n"
        "------------------------------\n"
        "🟢 AURUS - Админ\n"
        "🟢 Fezil - Админ\n"
        "🟢 Always - Админ\n"
        "🟢 FreeZy - Админ\n"
        "🟢 XenoS - Админ\n"
        "🟢 FlexeR - Админ\n"
        "🟢 Stalin - Админ",
        parse_mode="Markdown"
    )


# ==================== КОМАНДА IP ====================
@dp.message(Command("ip"))
async def cmd_ip(message: types.Message):
    await message.answer(
        "🟢 *Наши сервера CS:GO:*\n\n"
        "★★★ Counter-Strike: Global Offensive ★★★\n"
        "🟢 *Public:* 194.93.2.14:27015\n"
        "🟢 *AWP:* 62.122.215.48:27015\n"
        "🟢 *MiniGame:* 194.93.2.238:27015",
        parse_mode="Markdown"
    )


# ==================== КОМАНДА SERVERS ====================
@dp.message(Command("servers"))
async def cmd_servers(message: types.Message):
    text = """
🎮 *ЗАХОДИ НА НАШИ СЕРВЕРА!* 🎮

★ *PUBLIC* ★
`194.93.2.14:27015`

★ *AWP* ★
`62.122.215.48:27015`

★ *MINIGAME* ★
`194.93.2.238:27015`

⚡️ *Ждем тебя!* ⚡️
    """

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📋 Копировать Public", callback_data="copy_public")],
            [InlineKeyboardButton(text="📋 Копировать AWP", callback_data="copy_awp")],
            [InlineKeyboardButton(text="📋 Копировать MiniGame", callback_data="copy_minigame")]
        ]
    )

    await message.answer(text, parse_mode="Markdown", reply_markup=keyboard)


# ==================== КОМАНДА RULES ====================
@dp.message(Command("rules"))
async def cmd_rules(message: types.Message):
    rules_text = """
I. Общие пункты: 
1) Данные правила имеют силу на всех серверах MAX300FPS.RU для всех игроков сервера включая администраторов. 
2) Главные администраторы имеют право менять данные правила полностью или отдельные их пункты.

II. Игрок сервера обязан: 
1) Уважать и чтить чувства игроков играющих на сервере. 
2) Четко выполнять требования администраторов 
3) В случае возникновения у игрока конфликтной ситуации обращаться к администраторам сервера. 

III. Игроку сервера запрещается: 
1) Использовать сторонние программы, твики, скрипты, коды, конфиги, которые могут повлиять на процесс игры. 
2) Грубить, хамить другим игрокам запрещено.
3) Оскорблять других игроков сервера. 
4) Чрезмерно часто писать сообщения в чат, а так же говорить в микрофон (Спам). 
5) Писать в чат, а так же говорить в микрофон материалы рекламного характера. 
6) Без видимой на то причины использовать команды voteban, votekick. 
7) Специально убивать членов своей команды (Team kill). 

_____________________________________ 

I. Сроки банов за использование читов: 
1) AIMBOT - Вечный бан 
2) WallHack - Максимальный срок бана 1 месяц 
3) MultiHack, SpeedHack - Вечный бан 

_____________________________________ 

II. Общие нарушения: 
1) Перезаход на сервер в обход MUTE - Бан на 30 мин. 
2) TeamKill - Превый раз - кик, последующие бан на 1 час. 
3) Спам в чат (вкл. голосовой) - Первый раз предупреждение, последующие бан на 5 часов. 
4) Оскорбление игроков - Первый раз - предупреждение, последующие бан на 1 день (Максимум)

5) Отказ от проверки - Бан на неделю



Основные правила:
Администратор – это лицо всего сервера. Администратор должен вызывать у игроков уважение и руководиться только правилами сервера.
1. Администратору запрещается использовать команды kick\\ban без веских на то причин.
2. Запрещено менять карты на свое усмотрение ( кроме Старших и Гл. Администраторов ).
2.2 Администратор обязан:
-выдержать 24 раунда;
-поставить голосование за карту, если удовлетворено голосование то меняем («ЗА» не менее 40%);
- в голосование должно быть минимум 3-5 мапы;
-следить за разнообразием карт;
-если на сервере есть другие админы согласовывать с ними смену карты.
3. Запрещено кикать АФК игроков (для этого есть АФК кикер).
Исключение: если игрок АФК остался последним.
4. Администратор должен соблюдать баланс между командами.
5. Администратору запрещается поддаваться на провокации игроков, любого характера. В том числе вступать с игроком в дискуссии по владению мастерством русского мата.
6. Запрещается применять команды kick\\ban по отношению к другим администраторам.
Исключение: Старшие и Гл. Администраторы.
7. Администратор должен проявлять уважение к другому админу. Администраторы замеченные в ссорах на сервере будут наказаны ОБА. (Лишение админ. прав или на усмотрение Гл. Администратора)
8. Запрещается писать белыми буквами без особой необходимости ( поздороваться можно и как все, и вместо таких радужный приветствий лучше, по тихому, проверить незнакомых игроков ).
9. Администратору запрещено использовать:
- Скрипты на стрельбу (no recoil) - бан навсегда
- WallHack - бан навсегда
- SpeedHack - бан навсегда
- alias на стрельбу - бан навсегда

10. Разглашать или обсуждать устройство игрового процесса, предоставляемых услуг, специфики программного обеспечения, состояние дел на игровом сервере, а также какой-либо другой информации, которая стала ему доступна на момент, когда он находился/находится на должности Админа.

11. Разглашать пароли.
12. Спамить на сервере любую рекламу кроме нашего ресурса.
13. Передавать на постоянное или частичное пользование админку кому-либо.
14. Вы администратор и вы зафиксировали как другой админ играет с запрещенными программами, значит Вы должны сообщить об этом Ст. или Гл. Администраторам. Сделать скриншоты и демо.
15. Запрещается, без весомых доказательств, обвинять другого админа в каких либо проступках.
16. Администратор должен заранее предупредить Гл. или Ст. Администратора если он собирается отсутствовать на сервере более 5 дней.

17. Администратор обязан проводить проверку на читы в нашем дискорд сервере в голосовом чате. 


Администраторские права снимаются:
1. По решению главного администратора.
2. В случае не появления админа на сервере более 10 суток.
3. При жалобах со стороны игроков.
4. При нарушении правил.
5. По общему решению с другими админами.
Админу на которого поступит жалоба, будет сообщено в скайп .
Время ответа 1 день.

Каждый админ имеет право на ошибку, все мы люди. По этому за каждое нарушение правил/жалоба игрока/проступки админу будет сделан выговор. За каждый выговор последует лишение админ. прав на 1-3 дня.
*Каждый случай лишения админки рассматривается Гл.Администратором.
*Вернуть Админ.права можно на платной основе с согласием Ст. и Гл.Администратора.

** ВЫГОВОРА = ЛИШЕНИЕ АДМИНСКИХ ПРАВ**
ДЕНЬГИ ЗА АДМИН.ПРАВА НЕ ВОЗВРАЩАЮТСЯ
Каждый Администратор должен ознакомиться с правилами и обязуется их соблюдать.
Гл. Администратор оставляет за собой право изменять/добавлять правила.
"""

    part1 = rules_text[:3500]
    part2 = rules_text[3500:7000]
    part3 = rules_text[7000:]

    await message.answer(part1)
    if part2.strip():
        await message.answer(part2)
    if part3.strip():
        await message.answer(part3)


# ==================== КОМАНДА GAME (С ДИНАМИЧЕСКИМ КОЛИЧЕСТВОМ) ====================
@dp.message(Command("game"))
async def cmd_game(message: types.Message):
    # Список выдуманных имен
    fake_names = [
        "Алексей", "Дмитрий", "Максим",
    ]

    players = []
    real_count = 0
    chat_id = str(message.chat.id)

    try:
        # Получаем администраторов (всегда можно)
        if message.chat.type in ['group', 'supergroup']:
            admins = await bot.get_chat_administrators(message.chat.id)
            for admin in admins:
                if not admin.user.is_bot:
                    name = admin.user.first_name or admin.user.username or "Админ"
                    if name not in players:
                        players.append(name)
                        real_count += 1

        # Добавляем всех, кого запомнил бот
        if chat_id in group_members:
            for user_id, data in group_members[chat_id].items():
                name = data["name"]
                if name not in players:
                    players.append(name)
                    real_count += 1

        # Добавляем автора сообщения, если его еще нет
        author_name = (message.from_user.first_name or
                       message.from_user.username or
                       f"Игрок{random.randint(100, 999)}")
        if author_name not in players:
            players.append(author_name)
            real_count += 1

        # Если все еще мало, добавляем выдуманные
        if len(players) < 3:
            random.shuffle(fake_names)
            needed = 5 - len(players)
            players.extend(fake_names[:needed])

    except Exception as e:
        print(f"Ошибка в /game: {e}")
        players = [message.from_user.first_name or "Игрок"]
        random.shuffle(fake_names)
        players.extend(fake_names[:4])

    # Перемешиваем и выбираем
    random.shuffle(players)
    random_player = random.choice(players)

    # Список фраз
    phrases = [
        "{name} наверно сейчас дурачится",
        "а вот {name} сейчас спит или занимается чем-то неприличным",
        "давай заканчивай звонок {name} и поцелуй меня в жаркие уста, романтики хочется",
        "{name} сейчас точно ест пельмени",
        "{name} наверно играет в CS:GO и всех побеждает",
    ]

    phrase = random.choice(phrases)
    result = phrase.format(name=random_player)

    # Показываем динамическое количество
    total_players = len(players)
    real_players = real_count

    await message.reply(
        f"🎲 *Случайная игра (из {real_players} известных игроков, участвуют {total_players}):*\n\n{result}",
        parse_mode="Markdown"
    )


# ==================== ОБРАБОТЧИК ТЕКСТОВЫХ КНОПОК ====================
@dp.message(lambda message: message.text in [
    "🟢 Сайт проекта",
    "🟢 Discord Канал",
    "🟢 Цены на привилегии",
    "🟢 Администрация",
    "🟢 Наши сервера",
    "📜 Правила",
    "🎮 Заходи на сервера",
    "🎲 Случайная игра"
])
async def handle_buttons(message: types.Message):
    if message.text == "🟢 Сайт проекта":
        await cmd_website(message)
    elif message.text == "🟢 Discord Канал":
        await cmd_ds(message)
    elif message.text == "🟢 Цены на привилегии":
        await cmd_prices(message)
    elif message.text == "🟢 Администрация":
        await cmd_admins(message)
    elif message.text == "🟢 Наши сервера":
        await cmd_ip(message)
    elif message.text == "📜 Правила":
        await cmd_rules(message)
    elif message.text == "🎮 Заходи на сервера":
        await cmd_servers(message)
    elif message.text == "🎲 Случайная игра":
        await cmd_game(message)


# ==================== СБОР УЧАСТНИКОВ (ТОЛЬКО ДЛЯ ГРУПП) ====================
@dp.message(lambda message: message.chat.type in ['group', 'supergroup'])
async def collect_members(message: types.Message):
    # Сохраняем пользователя для рассылки
    users.add(message.from_user.id)
    save_users(users)

    chat_id = str(message.chat.id)
    user_id = str(message.from_user.id)

    # Инициализируем хранилище для этой группы
    if chat_id not in group_members:
        group_members[chat_id] = {}

    # Получаем имя пользователя
    name = (message.from_user.first_name or
            message.from_user.username or
            f"Игрок{random.randint(100, 999)}")

    # Сохраняем или обновляем участника
    group_members[chat_id][user_id] = {
        "name": name,
        "last_seen": datetime.datetime.now().isoformat(),
        "first_seen": group_members[chat_id].get(user_id, {}).get("first_seen",
                                                                  datetime.datetime.now().isoformat())
    }

    # Сохраняем в файл
    save_group_members(group_members)

    # Выводим статистику в консоль
    member_count = len(group_members[chat_id])
    print(f"📊 Группа {chat_id}: запомнено {member_count} участников")


# ==================== ОБРАБОТЧИК КОПИРОВАНИЯ IP ====================
@dp.callback_query(lambda c: c.data.startswith('copy_'))
async def process_copy(callback_query: types.CallbackQuery):
    await bot.answer_callback_query(callback_query.id)

    ip_addresses = {
        'copy_public': '194.93.2.14:27015',
        'copy_awp': '62.122.215.48:27015',
        'copy_minigame': '194.93.2.238:27015'
    }

    ip = ip_addresses.get(callback_query.data)
    if ip:
        await bot.send_message(
            callback_query.from_user.id,
            f"📋 IP адрес:\n`{ip}`\n\nСкопируй и вставь в CS:GO!",
            parse_mode="Markdown"
        )


# ==================== ЕЖЕЧАСНАЯ РАССЫЛКА ====================
async def hourly_reminder():
    while True:
        await asyncio.sleep(3600)

        current_time = datetime.datetime.now().strftime("%H:%M")

        # Подсчитываем общее количество запомненных участников во всех группах
        total_members = sum(len(members) for members in group_members.values())

        print(f"⏰ Часовая рассылка в {current_time}")
        print(f"📊 Всего пользователей бота: {len(users)}")
        print(f"👥 Запомнено участников групп: {total_members}")

        message_text = f"""
⏰ *НАПОМИНАНИЕ ({current_time})*

🎮 *ЗАХОДИ НА СЕРВЕРА MAX300FPS:*

★ PUBLIC ★
`194.93.2.14:27015`

★ AWP ★
`62.122.215.48:27015`

★ MINIGAME ★
`194.93.2.238:27015`

📊 *Статистика бота:*
• Пользователей: {len(users)}
• Участников в группах: {total_members}

⚡ *ЖДЕМ ТЕБЯ!* ⚡
        """

        for user_id in list(users):
            try:
                await bot.send_message(user_id, message_text, parse_mode="Markdown")
            except Exception as e:
                if "Forbidden" in str(e):
                    users.remove(user_id)
                    save_users(users)


# ==================== ЗАПУСК БОТА ====================
async def main():
    # Подсчитываем статистику при запуске
    total_members = sum(len(members) for members in group_members.values())

    print("=" * 50)
    print("✅ БОТ УСПЕШНО ЗАПУЩЕН!")
    print("=" * 50)
    print(f"📊 Пользователей в базе: {len(users)}")
    print(f"👥 Запомнено участников групп: {total_members}")
    print(f"⏰ Ежечасная рассылка: ВКЛЮЧЕНА")
    print("=" * 50)
    print("📋 Доступные команды:")
    print("  • /start - Запуск")
    print("  • /website - Сайт")
    print("  • /ds - Discord")
    print("  • /prices - Цены (С КАРТИНКОЙ)")
    print("  • /admins - Админы")
    print("  • /servers - Сервера")
    print("  • /rules - Правила")
    print("  • /game - Случайная игра")
    print("=" * 50)
    print("📝 Бот запоминает всех, кто пишет в группах!")
    print("=" * 50)

    asyncio.create_task(hourly_reminder())
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())