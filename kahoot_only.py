import asyncio
from kahoot import KahootClient
from kahoot.packets.server.question_start import QuestionStartPacket

# https://github.com/vehbiu/kahoot-py

'''
essentially what im doing is that each player plays THROUGH the main device
'''

class Player:
    def __init__(self, device):
        self.device = device
        self.kahoot = KahootClient()

        self.kahoot.on("connect", self.on_connect)


    async def on_connect(self, _):
        print(f"[{self.device}] connected")

    async def play(self, game_pin):
        await self.kahoot.join_game(game_pin, self.device)
        print(f"[{self.device}] disconnected")



async def main():
    game_pin = int(input("join code: ").replace(" ", ""))
    player = Player("buzzer 1")
    await player.play(game_pin)


asyncio.run(main())