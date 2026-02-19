"""
A tiny module that contains a function returning a greeting.
"""

def get_greeting(name: str = "world") -> str:
    """Return a greeting message.

    Parameters
    ----------
    name : str, optional
        The name to include in the greeting.

    Returns
    -------
    str
        A greeting string.
    """
    return f"Hello, {name}!"


if __name__ == "__main__":
    # When executed directly, print a greeting to the console.
    print(get_greeting())