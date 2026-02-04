from functools import wraps


class ConfigError(Exception):
    pass


def log_move(func):
    """Decorator that logs the result of a move-producing function."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        text = result if isinstance(result, str) else str(result)
        print(text)
        return result

    return wrapper


def handle_errors(func):
    """Decorator to catch and print user-friendly errors in console."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except FileNotFoundError as e:
            print(f"Error: File not found -> {e}")
        except ConfigError as e:
            print(f"Configuration Error: {e}")
        except ValueError as e:
            print(f"Value Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            pass

    return wrapper