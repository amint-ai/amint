from __future__ import annotations


class Amint:
    _instance: Amint | None = None

    def __init__(self):
        pass

    @staticmethod
    def init():
        if Amint._instance is not None:
            return

        Amint._instance = Amint()