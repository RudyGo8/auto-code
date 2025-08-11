# @File: _printer.py
#-*- coding: utf-8 -*-
# __author:"super"
# @time:2025/7/23 14:26
import functools

from rich.console import Console

console = Console()


def printer(start_msg, end_msg):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            console.print(f"[bold blue]<AutoCode> :hourglass_flowing_sand: {start_msg}[/bold blue]")

            result = func(*args, **kwargs)
            if result != 1:
                console.print(f"[bold green]<AutoCode> :white_check_mark: {end_msg}[/bold green]")

            return result

        return wrapper

    return decorator


def print_message(message, style="blink green", prefix="<AutoCode>"):
    console.print(f"[{style}]{prefix} {message}[/{style}]")
