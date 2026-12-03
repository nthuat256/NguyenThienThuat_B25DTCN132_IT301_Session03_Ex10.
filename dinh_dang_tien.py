"""Định dạng số tiền hiển thị trên biên lai chuyển tiền ví MoMo."""


def format_money(amount):
    if amount < 0:
        return "-" + format_money(-amount)

    if amount < 1000:
        return str(amount)

    first_part = format_money(amount // 1000)
    last_part = str(amount % 1000)

    if amount % 1000 < 10:
        last_part = "00" + last_part
    elif amount % 1000 < 100:
        last_part = "0" + last_part

    return first_part + "." + last_part


def receipt_line(name, amount):
    clean_name = " ".join(name.split())

    if clean_name == "":
        clean_name = "Không rõ người nhận"

    return "Chuyển tiền cho " + clean_name + ": " + format_money(amount) + "đ"


if __name__ == "__main__":
    for amount in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000):
        print(format_money(amount))
    print(format_money(-1500000))
    print(receipt_line("  Nguyễn   Văn An ", 1005000))
    print(receipt_line("   ", 20000))
