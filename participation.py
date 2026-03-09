def get_temperature() -> float:
    """ Temperature in Celsius from the user."""
    temp = float(input("Enter temperature in Celsius: "))
    return temp


def convert_temperature(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit


def show_result(celsius: float, fahrenheit: float) -> None:
    """Prints the result."""
    print(f"{celsius} degrees Celsius is equal to {fahrenheit} degrees Fahrenheit.")


def main() -> None:
    celsius = get_temperature()
    fahrenheit = convert_temperature(celsius)
    show_result(celsius, fahrenheit)


if __name__ == "__main__":
    main()