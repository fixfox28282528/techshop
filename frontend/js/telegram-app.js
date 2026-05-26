// Инициализация Telegram Web App API
let tg = window.Telegram.WebApp;

// Стратегия инициализации Telegram Web App
function initTelegramWebApp() {
    if (tg) {
        // Расширить приложение на весь экран
        tg.expand();
        
        // Установить цвет фона
        tg.setBackgroundColor('#f5f5f5');
        
        // Установить цвет заголовка
        tg.setHeaderColor('#0066cc');
        
        // Показать главную кнопку (если нужно)
        tg.MainButton.text = 'Оформить заказ';
        
        console.log('✅ Telegram Web App инициализирован');
        console.log('User ID:', tg.initDataUnsafe?.user?.id);
        console.log('Username:', tg.initDataUnsafe?.user?.username);
    } else {
        console.warn('⚠️ Telegram Web App не доступен');
    }
}

// Отправить данные обратно в бот
function closeApp(data) {
    if (tg && tg.sendData) {
        tg.sendData(JSON.stringify(data));
    } else {
        console.log('Данные для отправки:', data);
    }
}

// Инициализировать при загрузке страницы
document.addEventListener('DOMContentLoaded', initTelegramWebApp);
