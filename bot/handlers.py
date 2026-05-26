from aiogram import Router, types, F
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from bot.api_client import api_client
from bot.keyboards import Keyboards
from backend.config import settings
import logging

logger = logging.getLogger(__name__)

# Estados
class OrderForm(StatesGroup):
    waiting_for_address = State()
    waiting_for_payment = State()

# Router
router = Router()

# Команда /start
@router.message(Command("start"))
async def cmd_start(message: types.Message):
    """Команда /start - приветствие"""
    try:
        # Создать или получить пользователя
        user = await api_client.get_or_create_user(
            telegram_id=str(message.from_user.id),
            first_name=message.from_user.first_name,
            last_name=message.from_user.last_name,
            username=message.from_user.username
        )
        
        welcome_text = f"""👋 Здравствуйте, {message.from_user.first_name}!

Добро пожаловать в магазин техники! 

Здесь вы можете:
✅ Выбрать технику по выгодным ценам
✅ Оформить заказ прямо в Telegram
✅ Отследить статус вашего заказа
✅ Получить уведомление когда товар упакован

Выберите что вас интересует:"""
        
        await message.answer(welcome_text, reply_markup=Keyboards.main_menu())
    
    except Exception as e:
        logger.error(f"Error in cmd_start: {e}")
        await message.answer("❌ Ошибка подключения. Попробуйте позже.")

# Главное меню
@router.message(F.text == "🛍️ Каталог товаров")
async def catalog_handler(message: types.Message):
    """Открыть каталог товаров"""
    try:
        caption = """🌐 Вы можете открыть полный каталог магазина внутри Telegram.

Нажмите кнопку ниже, чтобы:
• Просмотреть все товары
• Выбрать нужный товар
• Добавить товары в корзину
• Оформить заказ"""
        
        await message.answer(
            caption, 
            reply_markup=Keyboards.open_app(settings.MINI_APP_URL)
        )
    except Exception as e:
        logger.error(f"Error in catalog_handler: {e}")
        await message.answer("❌ Ошибка подключения.")

@router.message(F.text == "📦 Мои заказы")
async def orders_handler(message: types.Message):
    """Получить мои заказы"""
    try:
        user = await api_client.get_user(str(message.from_user.id))
        orders = await api_client.get_user_orders(user["id"])
        
        if not orders:
            await message.answer(
                "📭 У вас нет заказов. Хотите перейти к каталогу?",
                reply_markup=Keyboards.open_app(settings.MINI_APP_URL)
            )
        else:
            text = "📦 **Ваши заказы:**\n\n"
            for order in orders:
                text += f"🔹 Заказ {order['order_number']}\n"
                text += f"  Статус: {order['status']}\n"
                text += f"  Сумма: {order['total_amount']} ₽\n"
                text += f"  Дата: {order['created_at'][:10]}\n\n"
            
            await message.answer(text, reply_markup=Keyboards.orders_inline(orders))
    
    except Exception as e:
        logger.error(f"Error in orders_handler: {e}")
        await message.answer("❌ Ошибка при загрузке заказов.")

@router.message(F.text == "ℹ️ О магазине")
async def about_handler(message: types.Message):
    """О магазине"""
    about_text = """ℹ️ **О нашем магазине**

Мы продаём качественную электронику по лучшим ценам!

📱 **Каталог включает:**
• Смартфоны (iPhone, Samsung, Xiaomi и др.)
• Ноутбуки (Apple, Dell, ASUS и др.)
• Планшеты
• Наушники
• Аксессуары (кабели, зарядки, чехлы)
• Игровые консоли и устройства

✨ **Наши преимущества:**
✅ Быстрая обработка заказов
✅ Гарантия на все товары
✅ Доставка по всей стране
✅ Поддержка 24/7

📞 **Нужна помощь?** Свяжитесь с администратором!"""
    
    await message.answer(about_text, reply_markup=Keyboards.main_menu())

@router.message(F.text == "👨‍💼 Связь с администратором")
async def contact_admin_handler(message: types.Message):
    """Связь с администратором"""
    contact_text = """👨‍💼 **Свяжитесь с администратором**

Наша команда поможет вам с:
✅ Выбором товара
✅ Консультацией по характеристикам
✅ Отслеживанием заказа
✅ Решением проблем

📧 **Способы связи:**
1. Нажмите кнопку ниже для прямой связи
2. Напишите на почту support@techshop.ru
3. Позвоните +7 (XXX) XXX-XX-XX

❗ Администратор свяжется с вами в течение 15 минут!"""
    
    await message.answer(contact_text, reply_markup=Keyboards.main_menu())

# Callback обработчики
@router.callback_query(F.data == "back_to_menu")
async def back_to_menu_callback(query: types.CallbackQuery):
    """Вернуться в главное меню"""
    await query.message.delete()
    await query.message.answer("Главное меню:", reply_markup=Keyboards.main_menu())
    await query.answer()

@router.callback_query(F.data.startswith("order_"))
async def order_detail_callback(query: types.CallbackQuery):
    """Детали заказа"""
    try:
        order_id = int(query.data.split("_")[1])
        order = await api_client.get_order(order_id)
        
        text = f"""📦 **Заказ {order['order_number']}**

Статус: {order['status']}
Статус оплаты: {order['payment_status']}
Сумма: {order['total_amount']} ₽
Доставка: {order['delivery_cost']} ₽
Дата: {order['created_at'][:10]}

**Товары:**
"""
        for item in order['items']:
            text += f"• {item['product']['name']} x{item['quantity']} - {item['price']*item['quantity']} ₽\n"
        
        payment_status = order.get("payment_status", "")
        if isinstance(payment_status, dict):
            payment_status = payment_status.get("value", payment_status)
        if str(payment_status) in ("Подтверждена", "CONFIRMED"):
            try:
                photo = await api_client.get_packed_photo(order_id)
                if photo:
                    text += f"\n✅ Заказ упакован! Фото доступно."
                else:
                    text += f"\n⏳ Заказ упаковывается..."
            except:
                text += f"\n⏳ Заказ упаковывается..."
        
        await query.message.edit_text(text, reply_markup=Keyboards.back_button())
        await query.answer()
    
    except Exception as e:
        logger.error(f"Error in order_detail_callback: {e}")
        await query.answer("❌ Ошибка при загрузке заказа", show_alert=True)

# Обработка пустых сообщений
@router.message()
async def echo_handler(message: types.Message):
    """Обработка неизвестных сообщений"""
    await message.answer(
        "Я не понимаю эту команду 😕\n\nВыберите из меню:",
        reply_markup=Keyboards.main_menu()
    )
