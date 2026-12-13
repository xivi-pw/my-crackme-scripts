
#!/usr/bin/env python3
import sys

KEY = (0x10, 0x20, 0x30)


def name_to_serial(name: str) -> str:
    return "".join(
        "%02X" % (ord(ch) & 0xFF ^ KEY[i % 3]) for i, ch in enumerate(name)
    )


def serial_to_name(serial: str) -> str:
    serial = serial.strip().upper()
    if len(serial) % 2:
        raise ValueError("serial hex length must be even")
    out = []
    for i in range(len(serial) // 2):
        b = int(serial[2 * i : 2 * i + 2], 16)
        out.append(chr(b ^ KEY[i % 3]))
    return "".join(out)


def main(argv):
    if len(argv) >= 3 and argv[1] == "encode":
        print(name_to_serial(argv[2]))
    elif len(argv) >= 3 and argv[1] == "decode":
        print(serial_to_name(argv[2]))
    elif len(argv) == 1:
        target = "5B134977135E7D13"
        name = serial_to_name(target)
        print("Serial : %s" % target)
        print("Name   : %s" % name)
        print("Check  : %s" % name_to_serial(name))
    else:
        print("usage: keygen.py encode <name> | decode <serial>")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
