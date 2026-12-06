def read_buttons(file_name):
    with open(file_name) as f:
        lines = f.readlines()
        buttons = lines[0].strip().split(' ')
    buttons = [b[1:-1] for b in buttons]
    return buttons

def apply_button(value:int , button: str) -> int:
    if button[0] == "*":
        return value * int(button[1:])
    elif button[0] == "/":
        return int(value / int(button[1:]))
    elif "->" in button:
        str_value = str(value)
        return int(str_value.replace(button[0], button[-1]))
    elif button == "oct":
        return int(oct(value)[2:])
    elif button == "bksp":
        str_value = str(value)
        if len(str_value) == 1:
            return 0
        else:
            return int(str_value[:-1])
    else:
        str_value = str(value)
        str_value += button
        return int(str_value)


def assignment1(buttons: list[str]):
    button_presses = {0: 0}
    seen_values = {0}
    new_values = {0}
    while new_values:
        value = new_values.pop()
        button_pressed = button_presses[value]
        if button_pressed == 3:
            continue
        for button in buttons:
            num_button_presses = button_pressed + 1
            arrived = apply_button(value, button)
            if arrived not in seen_values:
                new_values.add(arrived)

            if arrived not in button_presses or num_button_presses < button_presses[arrived]:
                button_presses[arrived] = num_button_presses

            seen_values.add(arrived)
    return sum(seen_values)

def assignment2(buttons: list[str]):
    button_presses = {0: 0}
    seen_values = {0}
    new_values = {0}
    while new_values:
        value = new_values.pop()
        button_pressed = button_presses[value]
        for button in buttons:
            num_button_presses = button_pressed + 1
            arrived = apply_button(value, button)
            if arrived > 9999:
                continue
            if arrived not in seen_values:
                new_values.add(arrived)

            if arrived not in button_presses or num_button_presses < button_presses[arrived]:
                button_presses[arrived] = num_button_presses

            seen_values.add(arrived)
    return sum(seen_values)

if __name__ == '__main__':
    buttons = read_buttons('./input.txt')
    result1 = assignment1(buttons)
    result2 = assignment2(buttons)
    print(f"Result: {result1}, Result2: {result2}")