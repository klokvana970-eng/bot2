import os
import aiohttp

GOOGLE_SCRIPT_URL = os.getenv("GOOGLE_SCRIPT_URL")

async def add_lead_to_sheet(name: str, phone: str, service: str, date_str: str):
    if not GOOGLE_SCRIPT_URL:
        return

    payload = {
        "date": date_str,
        "name": name,
        "phone": phone,
        "service": service
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(GOOGLE_SCRIPT_URL, json=payload) as response:
                return await response.text()
    except Exception as e:
        print(f"Ошибка отправки в Google Таблицу: {e}")
