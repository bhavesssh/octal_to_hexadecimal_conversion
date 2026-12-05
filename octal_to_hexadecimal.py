def convert_octal_to_hexadecimal(octal_str: str) -> str:
    if len(octal_str) == 0:
        raise ValueError("Octal string cannot be empty")

    decimal_val = 0

    # Step 1: Octal to Decimal
    for char in octal_str:
        if char not in "01234567":
            raise ValueError("Only digits 0 to 7 are allowed")

        decimal_val = decimal_val * 8 + int(char)

    # Step 2: Decimal to Hexadecimal
    hexadecimal_digits = "0123456789ABCDEF"
    hexadecimal_str = ""

    if decimal_val == 0:
        return "0"

    while decimal_val > 0:
        remainder = decimal_val % 16
        hexadecimal_str = hexadecimal_digits[remainder] + hexadecimal_str
        decimal_val = decimal_val // 16

    return hexadecimal_str


if __name__ == "__main__":
    try:
        octal_str = input("Enter an octal number: ")
        hexadecimal_val = convert_octal_to_hexadecimal(octal_str)
        print(hexadecimal_val)

    except ValueError as e:
        print(type(e).__name__)
        print(str(e))
