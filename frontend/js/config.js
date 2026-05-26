// На GitHub Pages URL подставляется из секрета API_URL (Actions).
// Локальный API: нужен HTTPS-туннель (ngrok), иначе сайт с GitHub не достучится до localhost.
window.APP_CONFIG = {
    API_URL: "http://localhost:8000",
};
