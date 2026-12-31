'''
my problem:
i need to create a kahoot client thing for every controller 
that connects to the bluetooth system of the device

and then that would allow the system to work

and then obviously each button would answer (shouldn't be too hard since im writing the characteristic)
and the answers would only come in during a specific window (this bit i need to code theorhetically, 
but all i have to do is listen for the first button press once i tell the controller go)
and you can only answer once blah blah blah (but kahoot should be able to take care of this bit)
'''

import asyncio
import argparse
import sys

import ble_only
from kahoot import KahootClient
from kahoot.packets.impl.respond import RespondPacket


BUTTON_TO_CHOICE = {
    6: 2,
    7: 0,
    8: 3,
    9: 1,
}

CHOICE_LABELS = {
    0: "🔴",
    1: "🔵",
    2: "🟡",
    3: "🟢",
}


def main():
    pass



if __name__ == "__main__":
    main()