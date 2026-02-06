from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

keyboard_price = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text='✅ Стоимость рекламы', callback_data='price_list')
            ]
        ]
    )