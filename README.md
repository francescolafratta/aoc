# aoc
My solutions for Advent of Code.

Submit an answer with `aoc_utils.submit_answer(year, day, part, answer)`, where
`part` is `1` or `2`. The function returns Advent of Code's feedback message.
It uses the `session` cookie from the environment or a `.env` file:

```python
import aoc_utils

print(aoc_utils.submit_answer(year=2026, day=1, part=1, answer=123))
```
