from alanbase.client import AlanbaseClient

# ПРИМЕР запроса к Alanbase API.
# Эндпоинт и параметры будут уточнены после предоставления документации.
#
# Предположительный пример GET-запроса:
# GET /api/admin/1.0/partners/{webmaster_id}/referral-link
#
# Пример ответа (структура уточняется):
# {
#     "data": {
#         "url": "https://dicebet.info/?ref=abc123"
#     }
# }

_client = AlanbaseClient()


async def get_referral_link(webmaster_id: str, username: str = "unknown") -> str:
    # TODO: заменить на реальный эндпоинт после изучения документации Alanbase
    endpoint = f"/api/admin/1.0/partners/{webmaster_id}/referral-link"
    response = await _client.get(endpoint, username=username)

    # TODO: уточнить путь к ссылке в ответе
    return response["data"]["url"]
