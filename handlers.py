from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton, FSInputFile
from keyboards import keyboard_price
import os

router = Router()


@router.message(CommandStart())
async def start(message: Message):


    text = ('📣 Реклама в чатах Краснодарского края\n\n'
         '✓ Крупнейшая сеть чатов\n'
         '✓ Суммарная аудитория 250к человек\n'
         '✓ Охвачены все города Краснодарского края\n'
         '✓ Положительные отзывы клиентов\n'
         '✓ Скидка до 90% по всей сети чатов\n\n'
         '📝 Как мы работаем:\n\n'
         '✓ Сотрудничаем с физ./юр. лицами\n'
         '✓ Выставляем счета для юр. лиц\n'
         '✓ Делаем копирайт (доп. услуга)\n'
         '✓ Маркируем рекламу в ОРД')



    await message.answer(text, reply_markup=keyboard_price)

@router.callback_query(F.data == 'price_list')
async def price_list(callback: CallbackQuery):
    text = ('🎯 Общий прайс на размещение рекламы:\n\n'
         '➡️ <a href="https://telegra.ph/Prajs-list-na-razmeshchenie-reklamy-v-chatah-Krasnodara-02-03">Прайс на рекламу в чатах по ГЕО</a>, есть пакеты со <a href="https://telegra.ph/Prajs-list-na-razmeshchenie-reklamy-v-chatah-Krasnodara-02-03">скидкой</a>\n'
         '\n'
         '👉 Стоимость размещения в одном чате - *500₽.\n\n'
         '🔥 Внимание! Акция! -70% за всю сеть!\n\n'
         '📌 Разместим по всей сети вашу рекламу <a href="https://t.me/addlist/8fGeGpWoxMVkNWIy">в 26 чатах Краснодарского края</a> с 70% скидкой!\n\n'
         '🔥 Стоимость размещения рекламной кампании по всей сети - всего 8\'100 руб. вместо 27\'000 руб.!\n\n'
         '💥 Спецпредложение для максимального охвата!!! Скидка -90% от первоначальной цены! ⬇️\n\n'
         '🎁 Размещение рекламы + 3 месяца размещения простых объявлений по всей сети - 10\'000руб. вместо 50\'000!!!\n\n'
         '🏷 Маркировка всей рекламы по акции - бесплатно!\n\n'
         '⚠️ Время проведения акции до 01.04.2026 включительно.\n\n'
         '❕ Внимание! Совершая оплату за рекламу в <a href="https://t.me/addlist/8fGeGpWoxMVkNWIy">чатах</a>, вы соглашаетесь с <a href="https://telegra.ph/Oferta-na-okazanie-uslug-po-razmeshcheniyu-reklamy-v-Klassifajd-chatah-02-03">договором-оферты</a>.\n\n'
         '* - стоимость маркировки рекламы 300руб.\n\n'
         '🤝 %name, зафиксируйте скидку на размещение рекламы до конца дня!\n'
         'Напишите тут или <a href="https://t.me/maks_manshilin?text=%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%2C%20%D1%85%D0%BE%D1%87%D1%83%20%D1%83%D1%82%D0%BE%D1%87%D0%BD%D0%B8%D1%82%D1%8C%20%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D1%8E%20%D0%BF%D0%BE%20%D1%80%D0%B0%D0%B7%D0%BC%D0%B5%D1%89%D0%B5%D0%BD%D0%B8%D1%8E%20%D1%80%D0%B5%D0%BA%D0%BB%D0%B0%D0%BC%D1%8B">менеджеру</a> что вы хотели бы забронировать размещение по акции ⬇️')


    # current_file_dir = os.path.dirname(os.path.abspath(__file__))
    # parent_dir = os.path.dirname(current_file_dir)
    photos_dir = os.path.join(os.getcwd(), 'pictures')
    photo_path = os.path.join(photos_dir, 'price_list.jpg')

    photo = FSInputFile(photo_path)


    await callback.message.answer_photo(photo='AgACAgIAAxkBAAMHaYNYKa1vzpSjC83-XL9UYIZ4QkQAAsAPaxtMPRhII0HlBx3ILKEBAAMCAAN5AAM4BA', caption=text, reply_markup=keyboard_price)



