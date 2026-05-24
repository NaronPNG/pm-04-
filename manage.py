#!/usr/bin/env python
"""Точка входа для команд Django."""
import os
import sys


DJANGO_SETTINGS = 'support_system.settings'


def main() -> None:
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', DJANGO_SETTINGS)
    try:
        from django.core.management import execute_from_command_line
    except ImportError as error:
        raise ImportError(
            'Не удалось импортировать Django. Убедитесь, что пакет установлен '
            'и активировано виртуальное окружение.'
        ) from error
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
