"""CLI: разбор аргументов и передача управления оркестратору (§10 TZ).

Заглушка шага 1: каркас без бизнес-логики, цель — доказать, что упаковка работает.
Подкоманды parse/stats/plot появятся на шаге 10; сейчас --help печатает справку,
а main возвращает 0.
"""

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Собрать парсер аргументов; подкоманды добавляются на шаге 10 (§10 TZ)."""
    return argparse.ArgumentParser(
        prog="hhru-parser",
        description="Парсер вакансий hh.ru: сбор, кэширование, аналитика.",
    )


def main(argv: list[str] | None = None) -> int:
    """Точка входа console_scripts: напечатать справку и вернуть код 0."""
    parser = build_parser()
    parser.parse_args(argv)  # --help и неизвестные флаги разбирает argparse
    parser.print_help()
    return 0
