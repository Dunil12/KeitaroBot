from keitaro.client import KeitaroClient

# ПРИМЕР запроса к Keitaro API.
# Управление правами доступа пользователей — реализуется по мере расширения бота.
#
# Пример тела PUT /admin_api/v1/users/{id}:
# {
#     "role": "admin",   # допустимые значения уточнить по документации
# }

_client = KeitaroClient()


async def set_user_role(user_id: int, role: str, username: str = "unknown") -> dict:
    payload = {"role": role}
    return await _client.put(f"/users/{user_id}", payload, username=username)
