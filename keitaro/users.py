from keitaro.client import KeitaroClient

# ПРИМЕР запроса к Keitaro API.
# Поля payload будут уточнены и дополнены позже.
#
# Пример тела POST /admin_api/v1/users:
# {
#     "login": "john_doe",
#     "password": "Abc123!@",
#     "source": "skak",           # допустимые значения: skak | partners | skak_and_partners
#     # ... остальные поля будут добавлены после уточнения
# }

_client = KeitaroClient()


async def create_user(login: str, password: str, source: str, username: str = "unknown") -> dict:
    payload = {
        "login": login,
        "password": password,
        "source": source,
        # TODO: добавить оставшиеся обязательные поля после уточнения
    }
    return await _client.post("/users", payload, username=username)


async def get_users(username: str = "unknown") -> list:
    return await _client.get("/users", username=username)


async def get_user(user_id: int, username: str = "unknown") -> dict:
    return await _client.get(f"/users/{user_id}", username=username)


async def update_user(user_id: int, payload: dict, username: str = "unknown") -> dict:
    return await _client.put(f"/users/{user_id}", payload, username=username)
