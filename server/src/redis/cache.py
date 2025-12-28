from rejson import Path, Client

class Cache:
    def __init__(self, json_client: Client):
        self.json_client = json_client

    async def get_chat_history(self, token: str):
        data = self.json_client.jsonget(
            str(token), Path.rootPath()
        )
        return data
