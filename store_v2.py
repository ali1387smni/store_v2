
# store_v2.py - Step 6: Final Version 2

TAX_PERCENT = 10  # Tax rate in percent
WIDTH = 40         # Width of printed lines


def read_name(prompt):
    """Ask until the user types a valid item name."""
    while True:
        text = input(prompt).strip()

        if text != "" and text.replace(" ", "").isalpha():
            return text.title()

        print("Use letters and spaces only.")


def read_positive_int(prompt):
    """Ask until the user types a positive whole number."""
    while True:
        text = input(prompt).strip()

        if text.isdecimal() and int(text) > 0:
            return int(text)

        print("Please enter a positive whole number.")


def make_item_code(name, number):
    """Build a code like NOT-001 from the first 3 letters."""
    return name.replace(" ", "")[:3].upper() + "-" + str(number).zfill(3)


def discount_percent(subtotal):
    """Return the discount percent for a subtotal."""
    if subtotal >= 2_000_000:
        return 10
    elif subtotal >= 500_000:
        return 5
    else:
        return 0


def calc_invoice(subtotal):
    """Return (percent, discount, tax, total) for a subtotal."""
    percent = discount_percent(subtotal)
    discount = subtotal * percent // 100
    after_discount = subtotal - discount
    tax = after_discount * TAX_PERCENT // 100
    total = after_discount + tax

    return percent, discount, tax, total


def print_invoice(receipt, item_count, subtotal):
    """Print the invoice for the given receipt text and totals."""
    percent, discount, tax, total = calc_invoice(subtotal)

    print()
    print(" INVOICE ".center(WIDTH, "="))
    print(f"{'Code':<8}{'Item':<14}{'Qty':>4}{'Total':>12}")
    print(receipt, end="")
    print("-" * WIDTH)

    print(f"{'Items':<14}: {item_count:>12}")
    print(f"{'Subtotal':<14}: {subtotal:>12,} Toman")
    print(f"{'Discount':<14}: {discount:>12,} Toman ({percent}%)")
    print(f"{'Tax':<14}: {tax:>12,} Toman ({TAX_PERCENT}%)")

    print("-" * WIDTH)
    print(f"{'Total to pay':<14}: {total:>12,} Toman")


def main():
    subtotal = 0       # Total before discount
    item_count = 0     # Total quantity of items
    item_number = 0    # Number of added lines
    receipt = ""       # Receipt text

    print(" Small Shop Cash Register - v2 ".center(WIDTH, "="))

    while True:
        print()
        print("1) Add item")
        print("2) Show current total")
        print("3) Print invoice and finish")
        print("4) Show receipt so far")
        print("0) Exit without invoice")

        choice = input("Choice: ").strip()

        match choice:
            case "1":
                name = read_name("Item name: ")
                price = read_positive_int("Unit price (Toman): ")
                qty = read_positive_int("Quantity: ")

                item_number += 1
                code = make_item_code(name, item_number)

                line_total = price * qty
                subtotal += line_total
                item_count += qty

                receipt += (
                    f"{code:<8}{name[:12]:<14}"
                    f"{qty:>4}{line_total:>12,}\n"
                )

                print(
                    f"{code} {name}: {qty} x {price:,} "
                    f"= {line_total:,} Toman"
                )

            case "2":
                lines = receipt.count("\n")
                print(
                    f"Lines: {lines} "
                    f"Items: {item_count} "
                    f"Total: {subtotal:,}"
                )

            case "3":
                if item_count == 0:
                    print("No items yet.")
                else:
                    print_invoice(receipt, item_count, subtotal)
                    break

            case "4":
                if receipt == "":
                    print("The receipt is empty.")
                else:
                    print(receipt, end="")

            case "0":
                print("Goodbye!")
                break

            case _:
                print("Invalid choice.")


main()
