import abc
import random
from enum import Enum
from typing import Literal

from tichu.states.tichu_state import CardPlay, TichuState


class PlayerType(Enum):
    HUMAN = "human"
    MINI_MAXI = "mini_maxi"
    LLM = "llm"
    RANDOM = "random"
    GREEDY = "greedy"


class Player(abc.ABC):
    def __init__(self, name: str = "Anonymous"):
        self.name = name
        self.player_idx: int | None = None
        self.player_type = PlayerType.HUMAN

    def set_game(self, player_idx: int):
        self.player_idx = player_idx

    def _get_input(self, prompt: str) -> str:
        return input(prompt).lower()

    @abc.abstractmethod
    def get_card_play(self, game_state: TichuState) -> CardPlay:
        pass

    @abc.abstractmethod
    def get_grand_tichu_play(
        self, game_state: TichuState
    ) -> Literal["pass", "grand_tichu"]:
        pass

    @abc.abstractmethod
    def get_push_play(self, game_state: TichuState) -> list[int]:
        pass

    def get_wish(self, game_state: TichuState) -> int | None:
        """Choose a rank only when the engine requests a Mah Jong decision.

        Parameters:
            game_state: State waiting for this player's wish.
        Returns:
            An ordinary rank, or None to make no wish.
        """
        return random.choice(range(2, 15))

    def get_dragon_recipient(self, game_state: TichuState) -> int:
        """Choose an opponent after winning a Dragon trick.

        Parameters:
            game_state: State waiting for the Dragon winner's decision.
        Returns:
            Opposing seat index.
        """
        return random.choice(self.get_opponents())

    def reset_for_new_round(self, game_state: TichuState):
        """Reset the player's state for a new round."""
        player_state = game_state.get_player_state(self.player_idx)
        player_state.hand.clear()
        player_state.card_stack.clear()
        player_state.has_passed = False
        player_state.tichu_called = False
        player_state.grand_tichu_called = False

    def get_opponents(self):
        if self.player_idx is None:
            msg = "Can not get opponent if player index is not set."
            raise ValueError(msg)
        if self.player_idx % 2 == 0:
            return [1, 3]
        return [0, 2]

    def __repr__(self):
        return f"Player(name={self.name})"
