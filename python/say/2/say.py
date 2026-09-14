NUMBERS = {
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four",
    "5": "five",
    "6": "six",
    "7": "seven",
    "8": "eight",
    "9": "nine",
}

TEENS = {
    "10": "ten",
    "11": "eleven",
    "12": "twelve",
    "13": "thirteen",
    "14": "fourteen",
    "15": "fifteen",
    "16": "sixteen",
    "17": "seventeen",
    "18": "eighteen",
    "19": "nineteen",
}

TENS = {
    "2": "twenty",
    "3": "thirty",
    "4": "forty",
    "5": "fifty",
    "6": "sixty",
    "7": "seventy",
    "8": "eighty",
    "9": "ninety",
}


def say(number):
    if number < 0 or number > 999_999_999_999:
        raise ValueError("input out of range")

    if number == 0:
        return "zero"

    def two_digits(num):
        if num == "00":
            return ""

        if num[0] == "0":
            return NUMBERS[num[1]]

        if num[0] == "1":
            return TEENS[num]

        result = TENS[num[0]]

        if num[1] != "0":
            result += f"-{NUMBERS[num[1]]}"

        return result

    def three_block(num):
        num = num.rjust(3, "0")

        parts = []

        if num[0] != "0":
            parts.append(f"{NUMBERS[num[0]]} hundred")

        remainder = two_digits(num[1:])
        if remainder:
            parts.append(remainder)

        return " ".join(parts)

    separators = ["", "thousand", "million", "billion"]
    parts = []

    block_index = 0

    while number:
        block = number % 1000

        if block:
            text = three_block(str(block))
            separator = separators[block_index]

            if separator:
                text += f" {separator}"

            parts.append(text)

        number //= 1000
        block_index += 1

    return " ".join(reversed(parts))