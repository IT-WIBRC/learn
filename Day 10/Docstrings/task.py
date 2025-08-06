def format_name(f_name, l_name):
    """
    Take the last name and the first name and return the concatenation of both in title case
    :param f_name: str
    :param l_name: str
    :return: str
    """
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"{formated_f_name} {formated_l_name}"


formatted_name = format_name("AnGeLa", "YU")

length = len(formatted_name)

""" 
My 
Multiline 
Comment 
"""