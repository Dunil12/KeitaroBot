from keitaro.client import KeitaroClient

# ПРИМЕР запроса к Keitaro API.
# Реализуется по мере расширения бота (вне scope v1.0).
#
# Пример тела POST /admin_api/v1/campaigns:
# {
#     "name": "My Campaign",
#     "alias": "my_campaign",
#     # ... остальные поля по документации
# }

_client = KeitaroClient()


async def create_campaign(payload: dict, username: str = "unknown") -> dict:
    return await _client.post("/campaigns", payload, username=username)


async def get_campaigns(username: str = "unknown") -> list:
    return await _client.get("/campaigns", username=username)


async def get_campaign(campaign_id: int, username: str = "unknown") -> dict:
    return await _client.get(f"/campaigns/{campaign_id}", username=username)


async def update_campaign(campaign_id: int, payload: dict, username: str = "unknown") -> dict:
    return await _client.put(f"/campaigns/{campaign_id}", payload, username=username)
