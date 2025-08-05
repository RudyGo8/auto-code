# @File: __init__.py.py
# -*- coding: utf-8 -*-
# __author:"super"
# @time:2025/7/22 20:35
from emoji import emojize
from pyfiglet import Figlet
from colorama import Fore, Style

__version__ = "1.1"
__description__ = "Docs as code, Auto as Finish by super."
__image__ = emojize(fr"""        {__description__}
                                  :rocket: :rocket: :rocket:
                                  version:{__version__}
""")

f = Figlet(font='slant')
ascii_art = f.renderText('AutoCode')
print(f"{Fore.CYAN}{Style.BRIGHT}{ascii_art}")
print(f"{Fore.YELLOW}{Style.BRIGHT}{__image__}")
