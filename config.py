# config.py
from kivy.core.text import LabelBase
from kivy.core.window import Window
from kivy.utils import platform
from kivy.metrics import dp



import os
font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'To Japan.ttf')
LabelBase.register(name='To Japan', fn_regular=font_path)

try:
    LabelBase.register(
        name='To Japan',
        fn_regular='fonts/To Japan.ttf'
    )
except:
    print("Шрифт не найден")


Window.size = (540, 960)  # или (360, 640)