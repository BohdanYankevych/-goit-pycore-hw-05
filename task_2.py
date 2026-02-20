from __future__ import annotations

import re
from collections.abc import Callable, Generator


def generator_numbers(text: str) -> Generator[float, None, None]:
    # Числа мають бути відокремлені пробілами з обох боків
    pattern = r"(?<=\s)\d+(?:\.\d+)?(?=\s)"
    for match in re.finditer(pattern, text):
        yield float(match.group())


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    return sum(func(text))


if __name__ == "__main__":
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        "1000.01 як основний дохід, доповнений додатковими надходженнями "
        "27.45 і 324.00 доларів."
    )
    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")  # 1351.46