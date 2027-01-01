import asyncio
from kahoot import KahootClient
from kahoot.packets.impl.respond import RespondPacket
from kahoot.packets.server.question_start import QuestionStartPacket
from kahoot.packets.server.question_end import QuestionEndPacket

# https://github.com/vehbiu/kahoot-py

'''
essentially what im doing is that each player plays THROUGH the main device
'''

class Player:
    def __init__(self, device):
        self.device = device
        self.kahoot = KahootClient()
        self.question = None
        self.num_choices = 0
        
        self.kahoot.on("connect", self.on_connect)
        self.kahoot.on("question_start", self.on_question_start)
        self.kahoot.on("question_end", self.on_question_end)

    async def on_connect(self, _):
        print(f"{self.device} connected")

    async def play(self, game_pin):
        await self.kahoot.join_game(game_pin, self.device)
        print(f"{self.device} disconnected")

    async def on_question_start(self, packet):
        self.num_choices = packet.number_of_choices
        self.question = packet.game_block_index
        print(f"{self.device} question {self.question + 1} ready")

    async def on_question_end(self, packet):
        self.question = None
        result = "correct" if packet.is_correct else "wrong"
        print(f"{self.device} {result} - score: {packet.total_score}")

    async def answer(self, choice):
        if self.question is None or choice >= self.num_choices:
            print(f"{self.device} - not accepting answers")
            return

        question, self.question = self.question, None
        await self.kahoot.send_packet(
            RespondPacket(self.kahoot.game_pin, choice, question)
        )
        print(f"[{self.username}] sent {choice}")


async def temp_input(player):
    while True:
        key = await asyncio.to_thread(input)
        choice = int(key.strip())
        if choice is not None:
            await player.answer(choice)



async def main():
    game_pin = int(input("join code: ").replace(" ", ""))
    player = Player("buzzer 1")

    keys = asyncio.create_task(temp_input(player))
    await player.play(game_pin)
    keys.cancel()


asyncio.run(main())