class Player:
    def __init__(self, name: str, symbol: str):
        if name == "" and symbol == "":
            self.name = "Aidan"
            self.symbol = "X"
            return

        if not name:
            raise ValueError("Player name cannot be empty.")
        if not symbol:
            raise ValueError("Player symbol cannot be empty.")
        if symbol not in {"X", "O"}:
            raise ValueError("Player symbol must be 'X' or 'O'.")

        self.name = name
        self.symbol = symbol