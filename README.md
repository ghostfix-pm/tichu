# tichu

[![PyPI - Version](https://img.shields.io/pypi/v/tichu.svg)](https://pypi.org/project/tichu)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/tichu.svg)](https://pypi.org/project/tichu)

-----

## Table of Contents

- [Installation](#installation)
- [License](#license)

## Installation

```console
pip install tichu
```

## Computer players

`RandomPlayer` chooses from the engine's generated moves at random.
`GreedyPlayer` chooses the move that sheds the most cards, preferring a lower
combination rank when sizes match. It inherits RandomPlayer's Grand Tichu and
exchange setup decisions. Both expose the same `get_card_play(state)` interface.

```python
from tichu.players.greedy_player import GreedyPlayer

player = GreedyPlayer("Greedy")
player.set_game(0)
```

## License

`tichu` is distributed under the terms of the [MIT](https://spdx.org/licenses/MIT.html) license.
