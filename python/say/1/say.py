NUMBERS = {
    "0": "",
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
    number_str = str(number)
    if number == 0:
        return "zero"

    def three_block(num : str):
        def first_two_digits(num):
            if num[0] == "0":
                return NUMBERS[num[1]]
            elif num[0] == "1":
                return TEENS[num]
            else:
                return f"{TENS[num[0]]}{("-" + NUMBERS[num[1]]) if num[1] != "0" else ""}"

        complete_block = num.rjust(3, "0")
        if complete_block == "000":
            return ""
        if num[:2] == "00":
            return NUMBERS[num[2]]
        return (f"{f"{NUMBERS[complete_block[0]]} hundred " if complete_block[0] != "0" else ""}"
                f"{first_two_digits(complete_block[1:])}")

    SEPARATORS = ["trillion", "billion", "million", "thousand", ""]
    result = ""

    while len(number_str) > 3:
        cur_block, number_str = number_str[-3:], number_str[:-3]
        cur_block_str = three_block(cur_block)
        cur_separator = SEPARATORS.pop()
        result = f"{f"{cur_block_str} {cur_separator} " if cur_block_str != "" else ""}{result}"

    result = f"{f"{three_block(number_str)} {SEPARATORS.pop()} " if number_str != "" else ""}{result}"
    return result.strip()
