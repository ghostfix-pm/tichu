"""Drive explicit engine states with existing player strategies and interactive clients."""

from typing import TYPE_CHECKING

from tichu.states.tichu_state import CardPlay, PlayState

if TYPE_CHECKING:
    from tichu.tichu import Tichu


def apply_card_decision(game: "Tichu", player_idx: int, decision: CardPlay):
    """Translate an existing strategy proposal into the explicit engine card API.

    Parameters:
        game: Game expecting an ordinary card decision.
        player_idx: Acting strategy's seat.
        decision: Existing strategy proposal; special decisions are handled later.
    Raises:
        InvalidPlayError: The proposed action is invalid.
    """
    if decision == "pass":
        game.pass_turn(player_idx)
    elif decision == "tichu":
        game.call_tichu(player_idx)
    else:
        cards, _ = decision
        game.next_turn(player_idx, cards)


def advance_player(game: "Tichu"):
    """Ask the relevant strategy for exactly one decision in the current state.

    Parameters:
        game: Game with initialized player strategies.
    Raises:
        InvalidPlayError: The strategy returns an illegal decision.
        ValueError: The state has no player decision to advance.
    """
    state = game.state
    if state.play_state == PlayState.GRAND_TICHU:
        seat = next(i for i in range(4) if i not in state.grand_decisions)
        game.select_grand_tichu(
            seat, game.players[seat].get_grand_tichu_play(state) == "grand_tichu"
        )
    elif state.play_state == PlayState.PUSH:
        seat = next(i for i in range(4) if i not in state.exchanges)
        game.push_cards(seat, list(game.players[seat].get_push_play(state)))
    elif state.play_state == PlayState.WISH:
        owner = state.decision_player_idx
        if owner is None:
            raise ValueError("Pending decision has no owner.")
        seat = owner
        game.select_wish(seat, game.players[seat].get_wish(state))
    elif state.play_state == PlayState.DRAGON:
        owner = state.decision_player_idx
        if owner is None:
            raise ValueError("Pending decision has no owner.")
        seat = owner
        game.select_dragon_recipient(
            seat, game.players[seat].get_dragon_recipient(state)
        )
    elif state.play_state == PlayState.CARD_PLAY:
        seat = state.current_player_idx
        apply_card_decision(game, seat, game.players[seat].get_card_play(state))
    else:
        raise ValueError(f"No player decision during {state.play_state}.")
