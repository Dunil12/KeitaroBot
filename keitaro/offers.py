from keitaro.client import KeitaroClient

# ПРИМЕР запроса к Keitaro API.
# Реализуется по мере расширения бота (вне scope v1.0).
#
# Пример тела POST /admin_api/v1/offers:
# {
#     "name": "My Offer",
#     "url": "https://referral-link-from-alanbase.com/...",   # реф. ссылка из Alanbase
#     # ... остальные поля по документации
# }

_client = KeitaroClient()


async def create_offer(payload: dict, username: str = "unknown") -> dict:
    # referral_url получается через alanbase/referrals.py и передаётся в payload["url"]
    return await _client.post("/offers", payload, username=username)


async def get_offers(username: str = "unknown") -> list:
    return await _client.get("/offers", username=username)


async def get_offer(offer_id: int, username: str = "unknown") -> dict:
    return await _client.get(f"/offers/{offer_id}", username=username)


async def update_offer(offer_id: int, payload: dict, username: str = "unknown") -> dict:
    return await _client.put(f"/offers/{offer_id}", payload, username=username)
