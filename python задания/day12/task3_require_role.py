"""Задание 3: декоратор @require_role("admin") проверяет user.role первого аргумента.
Это прообраз @permission_required из Django.
"""
from functools import wraps


def require_role(role):
    def decorator(func):
        @wraps(func)
        def wrapper(user, *args, **kwargs):
            if user.get("role") != role:
                raise PermissionError(f"Нужна роль «{role}»")
            return func(user, *args, **kwargs)

        return wrapper

    return decorator


@require_role("admin")
def delete_user(user, target):
    return f"{user['name']} удалил {target}"


if __name__ == "__main__":
    admin = {"name": "Иван", "role": "admin"}
    guest = {"name": "Гость", "role": "guest"}

    print(delete_user(admin, "spam_bot"))

    try:
        delete_user(guest, "spam_bot")
    except PermissionError as error:
        print("Отказано:", error)
