"""Ассемблер учебной виртуальной машины, вариант 23."""

import argparse
from pathlib import Path

import yaml

OPCODES = {"load": 13, "read": 57, "write": 17, "sqrt": 32}
ADDRESS_BITS = 28
CONSTANT_BITS = 27
OPCODE_BITS = 6
WORD_BYTES = 8


def parse(source):
    """Переводит последовательность YAML-команд в тройки A, B, C."""
    rows = yaml.safe_load(source)
    if not isinstance(rows, list):
        raise ValueError("ожидается список команд YAML")
    return [instruction(row, index) for index, row in enumerate(rows, 1)]


def instruction(row, index):
    if not isinstance(row, list) or len(row) != 3:
        raise ValueError(f"команда {index}: нужны мнемоника и два операнда")
    name, b, c = row
    if not isinstance(name, str) or name not in OPCODES:
        raise ValueError(f"команда {index}: неизвестная мнемоника {name}")
    bits = CONSTANT_BITS if name == "load" else ADDRESS_BITS
    for value, width in ((b, ADDRESS_BITS), (c, bits)):
        if type(value) is not int or not 0 <= value < 1 << width:
            raise ValueError(f"команда {index}: поле вне диапазона")
    return OPCODES[name], b, c


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    try:
        program = parse(args.source.read_text("utf-8-sig"))
        if args.test:
            for a, b, c in program:
                print(f"A={a}, B={b}, C={c}")
    except (OSError, ValueError, yaml.YAMLError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
