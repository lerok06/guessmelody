from imports import *
from kivy.metrics import dp

class SplashScreen(Screen):
    """Заставка при запуске приложения"""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.setup_ui()

    def setup_ui(self):
        layout = FloatLayout()

        # Фон
        self.bg = Image(
            source='resours/images/menu_bg2.jpg',
            allow_stretch=True,
            keep_ratio=False,
            size_hint=(1, 1)
        )
        layout.add_widget(self.bg)

        # КРУПНЫЙ ТЕКСТ С ПРЕДУПРЕЖДЕНИЕМ
        warning_container = self.create_warning_text()
        layout.add_widget(warning_container)

        # Гифка загрузки
        self.loading_gif = Image(
            source='resours/images/loading.gif',
            size_hint=(0.5, 0.3),
            pos_hint={'center_x': 0.5, 'center_y': 0.35},
            anim_delay=0.05
        )
        layout.add_widget(self.loading_gif)

        self.add_widget(layout)

    def create_warning_text(self):
        """Создаем крупный текст с предупреждением и возвращаем контейнер"""
        # Контейнер для текста
        container = FloatLayout(
            size_hint=(1, 0.4),
            pos_hint={'center_x': 0.5, 'center_y': 0.7}
        )

        # ТЕКСТ
        line1 = 'ПЕРЕД ИГРОЙ'
        line2 = 'ВЫБЕРИ СВОЙ'
        line3 = 'ВОЗРАСТ'
        full_text = f'{line1}\n{line2}\n{line3}'

        # Основной текст (с белым цветом и обводкой)
        main_label = Label(
            text=f'[color=FFFFFF]{full_text}[/color]',
            font_size=dp(50),
            font_name='To Japan',
            markup=True,
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            size_hint=(1, 1),
            halign='center',
            valign='middle',
            line_height=0.8
        )
        container.add_widget(main_label)

        return container

    def on_enter(self):
        """При входе на экран запускаем таймер"""
        Clock.schedule_once(self.go_to_menu, 7)

    def go_to_menu(self, dt):
        """Переход в главное меню"""
        self.manager.current = 'menu'