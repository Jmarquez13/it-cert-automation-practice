#!/usr/bin/env python3

import re

def validate_user(username: str, minlen: int) -> bool:

    if minlen < 1:

        raise ValueError("minlen must be at least 1")



    if len(username) < minlen:

        return False



    # Reject leading periods or underscores

    if username.startswith((".", "_")):

        return False



    # Only allow letters, numbers, dots, and underscores

    for char in username:

        if not (char.isalnum() or char in (".", "_")):

            return False



    return True





print(validate_user("blue.kale", 3))  # True

print(validate_user(".blue.kale", 3))  # False

print(validate_user("red_quinoa", 4))  # True

print(validate_user("_red_quinoa", 4))  # False
