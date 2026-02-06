import random
import secrets
import string


def generate_random_file_name(length: int = 40, extension: str = "") -> str:
    """Generate a random file name"""
    characters = string.ascii_letters + string.digits
    random_string = "".join(random.choice(characters) for _ in range(length))
    if extension:
        if "." in extension:
            pieces = extension.split(".")
            last_extension = pieces[-1]
            extension = last_extension
        return f"{random_string}.{extension}"
    return random_string


def generate_password(length: int = 8) -> str:
    """Function for generate password by length"""
    letters = string.ascii_letters
    digits = string.digits
    special_chars = r"""!"#$%&'()*+,-./:;<=>?@[]^_`{|}~"""
    symbols = letters + digits + special_chars
    while True:
        pwd = ""
        for i in range(length):
            pwd += "".join(secrets.choice(symbols))
        if (
                (any(char in letters for char in pwd))
                and (any(char in digits for char in pwd)) and
                (any(char in special_chars for char in pwd))
        ):
            break
    return pwd


def get_page(total: int, page: int or None, size: int or None) -> tuple:
    """Using for pagination"""
    if not size:
        size = total
    if not page:
        page = 1
    start = (page - 1) * size
    end = start + size
    if size:
        pages = total // size + bool(total % size)
    else:
        pages = 0
    return start, end, {
        "page": page, "size": size, "pages": pages, "total": total
    }
