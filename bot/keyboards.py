from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.types import WebAppInfo

class Keyboards:
    """Клавиатуры для бота"""
    
    # Главное меню
    @staticmethod
    def main_menu():
        """Главное меню пользователя"""
        keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🛍️ Каталог товаров")],
                [KeyboardButton(text="📦 Мои заказы")],
                [KeyboardButton(text="ℹ️ О магазине")],
                [KeyboardButton(text="👨‍💼 Связь с администратором")],
            ],
            resize_keyboard=True,
            one_time_keyboard=False
        )
        return keyboard
    
    # Inline клавиатура для каталога
    @staticmethod
    def categories_inline(categories):
        """Клавиатура с категориями"""
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text=cat["name"], callback_data=f"cat_{cat['id']}")] 
                for cat in categories
            ] + [
                [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_menu")]
            ]
        )
        return keyboard
    
    # Inline клавиатура для товаров
    @staticmethod
    def products_inline(products):
        """Клавиатура с товарами для просмотра"""
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text=f"📱 {prod['name'][:20]}...", callback_data=f"prod_{prod['id']}")] 
                for prod in products
            ] + [
                [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_categories")]
            ]
        )
        return keyboard
    
    # Inline клавиатура для товара
    @staticmethod
    def product_details(product_id, mini_app_url):
        """Клавиатура для детали товара"""
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="🛒 Добавить в корзину", web_app=WebAppInfo(url=f"{mini_app_url}?product_id={product_id}"))],
                [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_products")]
            ]
        )
        return keyboard
    
    # Inline клавиатура для открытия Mini App
    @staticmethod
    def open_app(mini_app_url):
        """Клавиатура для открытия Mini App"""
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="🌐 Открыть каталог", web_app=WebAppInfo(url=mini_app_url))],
                [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_menu")]
            ]
        )
        return keyboard
    
    # Inline клавиатура для заказов
    @staticmethod
    def orders_inline(orders):
        """Клавиатура со статусом заказов"""
        if not orders:
            keyboard = InlineKeyboardMarkup(
                inline_keyboard=[
                    [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_menu")]
                ]
            )
        else:
            keyboard = InlineKeyboardMarkup(
                inline_keyboard=[
                    [InlineKeyboardButton(text=f"заказ {ord['order_number'][-8:]}", callback_data=f"order_{ord['id']}")] 
                    for ord in orders
                ] + [
                    [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_menu")]
                ]
            )
        return keyboard
    
    # Inline клавиатура для оплаты
    @staticmethod
    def payment_keyboard():
        """Клавиатура для оплаты"""
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="✅ Я оплатил", callback_data="payment_done")],
                [InlineKeyboardButton(text="◀️ Отмена", callback_data="order_cancel")]
            ]
        )
        return keyboard
    
    # Inline «Назад» (для callback-сообщений)
    @staticmethod
    def back_button():
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="◀️ Главное меню", callback_data="back_to_menu")]
            ]
        )
