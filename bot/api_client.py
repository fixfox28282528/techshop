import aiohttp
from backend.config import settings


class APIClient:
    """Клиент для работы с Backend API"""

    def __init__(self, base_url: str | None = None):
        self.base_url = (base_url or settings.API_URL).rstrip("/")
        self._session: aiohttp.ClientSession | None = None

    async def start(self):
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession()

    async def close(self):
        if self._session and not self._session.closed:
            await self._session.close()
        self._session = None

    async def _request(self, method: str, endpoint: str, **kwargs):
        """Выполнить HTTP запрос"""
        await self.start()
        url = f"{self.base_url}{endpoint}"
        async with self._session.request(method, url, **kwargs) as response:
            if response.status in (200, 201):
                return await response.json()
            error = await response.text()
            raise Exception(f"API Error {response.status}: {error}")

    # Users
    async def get_or_create_user(
        self,
        telegram_id: str,
        first_name: str | None = None,
        last_name: str | None = None,
        username: str | None = None,
    ):
        data = {
            "telegram_id": telegram_id,
            "first_name": first_name,
            "last_name": last_name,
            "username": username,
        }
        return await self._request("POST", "/api/v1/users/", json=data)

    async def get_user(self, telegram_id: str):
        return await self._request("GET", f"/api/v1/users/{telegram_id}")

    async def update_user(self, telegram_id: str, **kwargs):
        return await self._request("PUT", f"/api/v1/users/{telegram_id}", json=kwargs)

    # Products
    async def get_categories(self):
        return await self._request("GET", "/api/v1/products/categories")

    async def get_products(self, category_id: int | None = None, skip: int = 0, limit: int = 20):
        url = f"/api/v1/products/?skip={skip}&limit={limit}"
        if category_id:
            url += f"&category_id={category_id}"
        return await self._request("GET", url)

    async def get_product(self, product_id: int):
        return await self._request("GET", f"/api/v1/products/{product_id}")

    async def search_products(self, query: str):
        return await self._request("GET", f"/api/v1/products/search/{query}")

    # Orders
    async def create_order(self, user_id: int, items: list, delivery_address: str | None = None):
        data = {
            "user_id": user_id,
            "items": items,
            "delivery_address": delivery_address,
        }
        return await self._request("POST", "/api/v1/orders/", json=data)

    async def get_user_orders(self, user_id: int):
        return await self._request("GET", f"/api/v1/orders/user/{user_id}")

    async def get_order(self, order_id: int):
        return await self._request("GET", f"/api/v1/orders/{order_id}")

    # Payments
    async def create_payment(
        self,
        order_id: int,
        amount: float,
        payment_method: str | None = None,
        receipt_url: str | None = None,
    ):
        data = {
            "amount": amount,
            "payment_method": payment_method,
            "receipt_url": receipt_url,
        }
        return await self._request("POST", f"/api/v1/payments/{order_id}", json=data)

    async def get_payment(self, order_id: int):
        return await self._request("GET", f"/api/v1/payments/{order_id}")

    # Packed Photos
    async def get_packed_photo(self, order_id: int):
        return await self._request("GET", f"/api/v1/admin/packed-photo/{order_id}")


api_client = APIClient()
