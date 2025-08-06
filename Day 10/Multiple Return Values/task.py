def format_name(f_name, l_name):
    if f_name == "" or l_name == "":
        return "You did not provide valid inputs"

    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"{formated_f_name} {formated_l_name}"


print(format_name("AnGEla", "YU"))

def is_leap_year(year):
    if not year % 4 == 0:
        return False

    if not year % 100 == 0:
        return True

    if year % 400 == 0:
        return True
    else:
        return False

is_leap_year(2024)