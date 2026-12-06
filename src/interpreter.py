"""Исполнение 64-битных команд и вывод диапазона памяти в JSON."""

import argparse
import json
import math
from pathlib import Path

if __package__:
    from .assembler import ADDRESS_BITS, CONSTANT_BITS, OPCODES
    from .assembler import OPCODE_BITS, WORD_BYTES
else:
    from assembler import ADDRESS_BITS, CONSTANT_BITS, OPCODES
    from assembler import OPCODE_BITS, WORD_BYTES

ADDRESS_LIMIT = 1 << ADDRESS_BITS


def address(value):
    """Проверяет адрес ячейки, включая адрес косвенной записи."""
    if type(value) is not int or not 0 <= value < ADDRESS_LIMIT:
        raise ValueError(f"недопустимый адрес {value}")
    return value


def decode(word):
    """Извлекает поля текущей команды из ячейки общей памяти."""
    if type(word) is not int or word < 0:
        raise ValueError("недопустимое машинное слово")
    a = word % (1 << OPCODE_BITS)
    b = (word >> OPCODE_BITS) % ADDRESS_LIMIT
    c = word >> (OPCODE_BITS + ADDRESS_BITS)
    width = CONSTANT_BITS if a == OPCODES["load"] else ADDRESS_BITS
    if a not in OPCODES.values() or c >= 1 << width:
        raise ValueError("неизвестный код операции или ненулевые старшие биты")
    return a, b, c


def execute(binary):
    """Выполняет программу в общей памяти команд и данных по словам."""
    if len(binary) % WORD_BYTES or len(binary) // WORD_BYTES > ADDRESS_LIMIT:
        raise ValueError("недопустимый размер программы")
    memory = {i // WORD_BYTES: int.from_bytes(binary[i:i + WORD_BYTES],
                                              "little")
              for i in range(0, len(binary), WORD_BYTES)}
    for pc in range(len(memory)):
        a, b, c = decode(memory[pc])
        if a == OPCODES["load"]:
            memory[b] = c
        elif a == OPCODES["read"]:
            memory[b] = memory.get(c, 0)
        elif a == OPCODES["write"]:
            memory[address(memory.get(c, 0))] = memory.get(b, 0)
        else:
            memory[c] = math.sqrt(memory.get(b, 0))
    return memory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("dump", type=Path)
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    try:
        if address(args.start) > address(args.end):
            raise ValueError("начало диапазона больше конца")
        memory = execute(args.binary.read_bytes())
        values = {i: memory.get(i, 0) for i in range(args.start, args.end + 1)}
        args.dump.write_text(json.dumps(values, indent=2) + "\n", "utf8")
    except (ValueError, OSError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
