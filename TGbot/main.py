import telebot
from pyexpat.errors import messages
from telebot import types
import webbrowser
import requests
from requests import get
import time

class ProfkomBot:
    def get_updates(self):
        url = 'https://api.telegram.org/bot<6966423196:AAE6JougG1Ct0zfniRXGPF9fpc78t4XaprQ>/getUpdates'
        retries = 3
        delay = 5  # seconds

        for _ in range(retries):
            try:
                response = requests.get(url)
                # Обработка ответа
                break  # Выход из цикла при успешном запросе
            except requests.exceptions.ProxyError:
                time.sleep(delay)  # Задержка перед повторной попыткой

    # Другие методы класса

    def run(self):
        self.get_updates()
        self.bot.polling(none_stop=True)
    def __init__(self, token):
        self.bot = telebot.TeleBot(token)
        self.about = """
ППОС – это организация студентов для студентов, в которой тебя всегда готовы выслушать и поддержать.

Первичная профсоюзная организация занимается:
• представительством и защитой прав и интересов;
• повышением качества жизни членов Профсоюза;
• консультацией по вопросам оформления материальной поддержки, социальной и повышенной стипендий, льгот Кемеровской области, доплаты членам «Ассамблеи звёзд» Кузбасса.

Профсоюз – это площадка для развития и реализации твоих талантов, амбиций, знаний и умений. Наша организация проводит множество форумов и конкурсов, направленных на повышение уровня знания законодательства, профессиональных компетенций, развитие лидерских качеств и установление командного взаимодействия. Например, конкурсы «Учитель года России», «Воспитатель года России», «Студенческий лидер», «Ты – лидер», «Общага».

Мы про надёжность и комфорт! С нами ты – часть большой студенческой экосистемы России. Создавай тренды молодёжной политики вместе с нами!
                """
        self.site = """
        По данной ссылке вы можете перейти в группу нашей Первичной Профсоюзной организации:
https://vk.com/profkom_kgpi"""
        self.commands = """
/start - Запуск бота
/help - Список доступных команд
/about - Информация о первичной профсоюзной организации студентов
/menu - Виды помощи студентам
        """
        self.StipSize="""
Размеры стипендий🤩:

- Государственная академическая стипендия (ГАС) - 2800 руб.

- Государственная академическая стипендия для "отличников" (ГАС + 50%) - 4200 руб.

- Государственная социальная стипендия (ГСС) - 4200 руб.

- Повышенная государственная гоциальная стипендия (ПГСС) - 7300 руб.

Размеры стипендий для студентов приоритетных направлений (ПИЭ, ПМИб, МОАИС, ММ, ИВТ, ТБ):

- Государственная академическая стипендия (ГАС) — 4200 руб.

- Государственная академическая стипендия для «отличников» (ГАС + 50%) — 6300 руб.
"""

        self.GSS = (
    """ГОСУДАРСТВЕННАЯ СОЦИАЛЬНАЯ СТИПЕНДИЯ (ГСС) 😌

Это способ поддержки студентов. Он представляет собой денежную выплату, которая выплачивается в целях поддержки каждый месяц определенным категориям обучающихся.

Согласно статье 36 ФЗ «Об образовании в Российской Федерации» (№273) на государственную социальную стипендию имеют право:

- студенты, являющиеся детьми-сиротами и детьми, оставшимися без попечения родителей; 

- студенты, потерявшие в период обучения обоих или единственного родителя;

- студенты, подвергшиеся воздействию радиации, вследствие различных радиационных катастроф;

- студенты, являющиеся детьми-инвалидами, инвалидами с детства, инвалидами I, II групп;

- студенты, являющиеся инвалидами вследствие военной травмы, и ветеранами боевых действий, а также студенты, проходившие не менее 3-х лет военную службу по контракту;

- студенты, получившие ГСП — государственную социальную помощь (малоимущие и малообеспеченные семьи и одинокопроживающие граждане).

ГДЕ ОФОРМЛЯТЬ ГСП? 

Государственную социальную помощь можно оформить в органах социальной защиты населения по месту регистрации (регистрация либо временная, либо постоянная).

ВАЖНО❗❗❗ 

❗ГСС назначается со дня, подачи уведомления о ГСП в институт и написания заявления о назначении ГСС (принести уведомление необходимо в Отдел молодежной и социальной политики (ОМиСП) по адресу ул. Циолковского, 23, каб. 111).
❗Студентам, являющимся детьми-сиротами и детьми, оставшимися без попечения родителей государственная социальная стипендия назначается на весь период обучения.
❗️Студентам, являющимся детьми-инвалидами, инвалидами с детства, инвалидами I и II групп государственная социальная стипендия назначается на весь период обучения или по месяц окончания действия основания, указанного в подтверждающем документе.
❗Студентам, которые получают государственную социальную помощь, государственная социальная стипендия назначается с даты подачи документа на год от даты назначения ГСП (затем необходимо получить ГСП заново).
❗Размер ГСС в КГПИ ФГБОУ ВО «КемГУ» равен 4032 руб. (с учетом вычета профсоюзного взноса).\n"""
)
        self.register_handlers()

    def register_handlers(self):
        @self.bot.message_handler(commands=['site', 'website'])
        def site(message):
            self.bot.reply_to(message, self.site)

        @self.bot.message_handler(commands=['about'])
        def send_about(message):
            self.bot.reply_to(message, self.about)

        @self.bot.message_handler(commands=['help'])
        def send_help(message):
            self.bot.reply_to(message, self.commands)

        @self.bot.message_handler(commands=['start'])
        def main(message):
            self.bot.send_message(message.chat.id, f'Привет, {message.from_user.first_name}! Я чат-бот ППОСик, здесь ты можешь выбрать интересующий тебя вопрос из меню о нашей Первичной профсоюзной организации студентов💚')
            self.bot.send_photo(message.chat.id, get("https://sun9-63.userapi.com/impg/EGas-uhzB1usNzqDA3rrC6LIcgkxx-7kKS-K6A/IIeAgklpT4Y.jpg?size=1000x1000&quality=95&sign=8272b847659d2d38b238b9c98235233c&type=album").content)

        @self.bot.message_handler(commands=['predsed'])
        def send_faculty_buttons(message):
            markup = types.InlineKeyboardMarkup()
            faculties = [
                ('ФИМЭ', 'pres_ФИМЭ'),
                ('ФФКЕП', 'pres_ФФКЕП'),
                ('ФФ', 'pres_ФФ'),
                ('ФПП', 'pres_ФПП'),
                ('ФИП', 'pres_Фип')
            ]
            for name, callback_data in faculties:
                markup.add(types.InlineKeyboardButton(name, callback_data=callback_data))
            self.bot.send_message(message.chat.id, "Выберите факультет:", reply_markup=markup)

        @self.bot.callback_query_handler(func=lambda call: call.data.startswith('pres_'))
        def callback_query(call):
            faculty_info = {
                'pres_ФИМЭ': ("Ваш председатель - Хрипкова Дарья", "https://vk.com/d.dmitrieevna",
                              "https://sun9-54.userapi.com/impg/SfDy79JRoEcvYxj0QRdh9anq-1PZhWJfxsebzQ/vFexGM_GF7w.jpg?size=1080x1080&quality=95&sign=04417354b4da11ee39015ce212ad20cd&type=album"),
                'pres_ФФКЕП': ("Ваш председатель - Самойлова Анастасия", "https://vk.com/lililis_15",
                               "https://sun9-77.userapi.com/impg/kqtJDhxfYSMc6uYfdVoVU2KHaG8OwqKhPzeZsg/ZnKZK5MiqKY.jpg?size=1080x1080&quality=95&sign=47a37caee08c96a6ddb13b1299648dab&type=album"),
                'pres_ФФ': ("Ваш председатель - Зырянова Полина", "https://vk.com/zyryanchikkk",
                            "https://sun9-13.userapi.com/impg/QlB35d5vkUscneXeW2qzTsAxpDMXguBiwPonIg/LZKgWYdXHJE.jpg?size=1080x1080&quality=95&sign=f1a37569fd506383d45ab271c4bb4533&type=album"),
                'pres_ФПП': ("Ваш председатель - Зиганшина Алина", "https://vk.com/alina.ziganshina22",
                             "https://sun9-11.userapi.com/impg/Tw3rR37YCoC6govrVoCdujHgFhcXLIwyVDbP4A/pxr3tO2GFMM.jpg?size=1080x1080&quality=95&sign=d60cd7c900a79a41cf62b09f2fc0570f&type=album"),
                'pres_Фип': ("Ваш председатель - Игушева Анна", "https://vk.com/anakondanvkz",
                             "https://sun9-69.userapi.com/impg/1SJkzHHlIt3ZKPk5Mh80hhobWR950ZeCCIeLHg/JMB9EnGteAs.jpg?size=1080x1080&quality=95&sign=4290da6338722e63af4264658a89b0cf&type=album")
            }
            info, vk_link, photo_url = faculty_info.get(call.data, ("", "", ""))
            caption = f"{info}\nВК: {vk_link}"
            photo = requests.get(photo_url).content
            self.bot.send_photo(call.message.chat.id, photo, caption=caption)

        @self.bot.message_handler(commands=['menu'])
        def send_menu(message):
            keyboard = types.InlineKeyboardMarkup()
            options = [
                ("Узнать размеры стипендии", 'stipend'),
                ("Узнать Руководителя организации и руководителей направлений профсоюзной работы", 'chairman'),
                ("Категории материальной помощи", 'material_aid'),
                ("Оформление ГСС", 'gs_registration')
            ]
            for text, callback_data in options:
                keyboard.add(types.InlineKeyboardButton(text, callback_data=callback_data))
            self.bot.send_message(message.chat.id, "Здравствуйте! Чем я могу помочь Вам?", reply_markup=keyboard)

        @self.bot.callback_query_handler(
            func=lambda call: call.data in ['stipend', 'chairman', 'material_aid', 'gs_registration'])
        def menu_callback_query(call):
            if call.data == 'stipend':
                self.bot.send_message(call.message.chat.id, self.StipSize)
            elif call.data == 'chairman':
                self.bot.send_message(call.message.chat.id,
                                      "Хотим познакомить тебя с руководителем нашей организации и его заместителями, курирующими различные направления профсоюзной работы.")
                media = [
                    types.InputMediaPhoto(requests.get(
                        "https://sun9-72.userapi.com/impg/wZZZq_MKLCg5y-OHcDY7-iP05nEOMCsQAGdGsA/x96dGS3FiFs.jpg?size=1080x1080&quality=95&sign=a2f77a18a8e7d85941f2b414872845d1&type=album").content),
                    types.InputMediaPhoto(requests.get(
                        "https://sun9-13.userapi.com/impg/GEWHCZqG2oI2qrOoWDCRU8KKuIFapd31yBS60Q/22vf2U_tG2w.jpg?size=1080x1080&quality=95&sign=9cd863b4bda1a52f20c41156660af3d5&type=album").content),
                    types.InputMediaPhoto(requests.get(
                        "https://sun9-9.userapi.com/impg/9-zAvWXUdsB8f7lRUJ-wMflXsCaHN2DkeQ4Rlg/gnpd41qN6Fs.jpg?size=1080x1080&quality=95&sign=4ddb7e6bfcf86ece14a6d06897a7da4a&type=album").content),
                    types.InputMediaPhoto(requests.get(
                        "https://sun9-43.userapi.com/impg/koiBGyCsYlN5DQJ9VSvDUcFnXO71p_ygwxAXhw/f6X13uM8vfw.jpg?size=1080x1080&quality=95&sign=1e38d8621b1a23cc9cdfce7ad3eff3f1&type=album").content)
                ]
                self.bot.send_media_group(call.message.chat.id, media)
            elif call.data == 'material_aid':
                material_aid_text = (
                    "Материальная помощь — это единовременная (не ежемесячная) социальная поддержка в форме денежной выплаты, "
                    "оказываемая нуждающимся студентам, обучающимся на бюджетной основе.\n\n"
                    "Материальная помощь назначается и выплачивается на основании личного заявления обучающегося, в котором "
                    "указана причина обращения. Пример заявления прикреплён ниже. Размер выплаты устанавливается индивидуально, "
                    "зависит от причины обращения студента и имеющегося фонда.\n\n"
                )
                self.bot.send_message(call.message.chat.id, material_aid_text)
                self.bot.send_message(call.message.chat.id,"Необходимые документы и пример:")
                self.bot.send_message(call.message.chat.id, "Пакет документов должен в себе содержать:\n"
                                                               "— заявление (заявление заполняется по образцу от руки синей пастой, не забывайте указывать номер "
                                                               "телефона, дату и подпись);\n"
                                                               "— документ(-ы), подтверждающие причину обращения (справки, свидетельства, чеки, выписки и т.д.).\n\n"
                                                               "Если ты подаёшь заявление впервые, также необходимо приложить копии следующих документов:\n"
                                                               "— ПАСПОРТ;\n"
                                                               "— ИНН;\n"
                                                               "— СНИЛС.")
                photo = "https://sun9-33.userapi.com/impg/xU1yYRiiSBzdZ80BgzdrtttD-I3V_V32vuM7JA/Y1F4HBhAoo0.jpg?size=782x1080&quality=95&sign=6e2cab480868e27a69c0f63918106ceb&type=album"
                photo_url = requests.get(photo).content
                self.bot.send_photo(call.message.chat.id, photo_url)
                self.bot.send_message(call.message.chat.id, "Категории материальной поддержки:")
                media2 = [
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-19.userapi.com/impg/cLT2-90ZOG9vKyg5kGHD8Tss9run1AGt-AbbSg/VF2-0r0Rtn8.jpg?size=821x705&quality=95&sign=b57b301d6a5686094c002f7a9f332b4b&type=album").content),
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-63.userapi.com/impg/-qpIIPAqddL4c-gWDVyZU0d6FxOawiC9NVaOKQ/ScyvgRGNNk4.jpg?size=817x471&quality=95&sign=a35ebac02deb5ea71a69d596dd0c4b74&type=album").content),
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-40.userapi.com/impg/3fDFBLfXhIvAqo0hoeWsPmcuINYwjN-qYVllAQ/P1UeNdVnm8A.jpg?size=819x745&quality=95&sign=0242b928303d0a305ebcf8c7ec033577&type=album").content),
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-75.userapi.com/impg/zj0avmlunkuRfBR79WTsrSNZp79y_EZQI5Ve3A/AwgH6alPEmY.jpg?size=820x489&quality=95&sign=fda0f11f12b3c9b9cb0fad0ea1ca90c2&type=album").content),
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-10.userapi.com/impg/RrSax0jaI7lVTdR8EeVvwxGNWwmP4A-S-ql7wg/nBe-hlTgzJA.jpg?size=823x744&quality=95&sign=3b4ce5340ea6003d1f6c055e31d12dd8&type=album").content),
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-74.userapi.com/impg/JsUEgD7AFeNfo-wLh6gSkB1HuQ_XfyRH9VTsHg/V9y7StAlN44.jpg?size=819x750&quality=95&sign=747249d96721517ab9c4d31a1ceb291e&type=album").content),
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-8.userapi.com/impg/camvqwf8xfRmCIhbjxm2ZNh0FHD-ltyc--Gcxg/AJcyXpOJs54.jpg?size=818x297&quality=95&sign=7d645cb9dfdb5aecd4fce4245fd40fea&type=album").content),
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-73.userapi.com/impg/0w1kRsdb8mn0-83iUNh7EXQPiVmeXtIzifPQEA/NfnFwMBckI0.jpg?size=818x665&quality=95&sign=947dca20cac9d21a4d60347096684999&type=album").content),
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-45.userapi.com/impg/nkk_MQjLgXaZv6JtxNe8DvWYvYV8W8VBkHJyYg/OVesY5Voas0.jpg?size=825x514&quality=95&sign=fc9348b175ef6a09fdb3fc653062b12a&type=album").content),
                            types.InputMediaPhoto(requests.get(
                                "https://sun9-37.userapi.com/impg/JErvLGlVIIdhUgo2sFYEQtEBB1xggmHl7PpB7Q/BaVLQ9RuTHg.jpg?size=821x661&quality=95&sign=2f3371f84748579a206e9c764e060519&type=album").content,
                                                  caption="Здесь вы можете увидеть все категории материальной поддержки со списком документов и формулировкой для заявления")
                        ]
                self.bot.send_media_group(call.message.chat.id, media2)
            elif call.data == 'gs_registration':
                self.bot.send_message(call.message.chat.id, self.GSS)
                self.bot.send_message(call.message.chat.id, "Необходимые документы:")
                self.bot.send_message(call.message.chat.id, """
\t1. Справка об обучении с гербовой печатью (заказывать в деканате). \n
\t2. Справка о ваших доходах за последние 3 месяца, предшествующих одному календарному месяцу перед месяцем подачи заявления на ГСП (заказывать в деканате).\n
\t3. Справка о составе семьи по месту жительства.\n
\t4. Справки о доходах членов семьи за последние 3 месяца. \n
\t5. Паспорт.\n
\t6. СНИЛС.\n
\t7. ИНН.\n
\t8. Реквизиты счета для получения ГСП (Сбербанк МИР).\n
\t Рекомендуем уточнять набор документов конкретно для своей ситуации в Управлении социальной защиты населения по месту жительства. В разных отделениях они могут незначительно отличаться.\n\n""")
                self.bot.send_message(call.message.chat.id, "Шаги по оформлению:")
                self.bot.send_message(call.message.chat.id,"""
\t1. Записываемся на прием в Управление социальной защиты населения (УСЗН).\n
\t2. Собираем пакет документов.\n
\t3. Приходим на прием в Управление социальной защиты населения по месту жительства и отдаем весь пакет документов.\n
\t4. Ждем пока будет готово уведомление.\n
\t5. Получаем уведомление о назначении ГСП (государственной социальной помощи).\n
\t6. Относим уведомление в 1 корпус (Циолковского, 23) в ОМиСП (111 кабинет).\n
\t7. Радуемся стипендии!\n\n
                """)

        @self.bot.message_handler(func=lambda message: True)
        def echo_all(message):
            self.bot.send_message(message.chat.id, "Пожалуйста, используйте меню для выбора опции.")

        @self.bot.message_handler(func=lambda message: True)
        def unknown_command(message):
            self.bot.reply_to(message, "Данной команды не существует 🤷‍♂️")

    def run(self):
        self.bot.polling(none_stop=True)

if __name__ == "__main__":
    token = '6966423196:AAE6JougG1Ct0zfniRXGPF9fpc78t4XaprQ'
    bot = ProfkomBot(token)
    bot.run()