from imports import *
from config import *
from splash_screen import SplashScreen
from kivy.metrics import dp
from kivy.core.text import LabelBase
from kivy.core.window import Window
from kivy.utils import platform



class SettingsManager:
    SETTINGS_FILE = 'game_settings.json'

    def __init__(self):
        self.settings = self.load_settings()

    def load_settings(self):
        """Загрузка настроек из файла"""
        default_settings = {
            'music_volume': 0.5,
            'game_volume': 0.5,
            'music_enabled': True,
            'selected_age': '3-7',
        }

        if not os.path.exists(self.SETTINGS_FILE):
            return default_settings

        try:
            with open(self.SETTINGS_FILE, 'r', encoding='utf-8') as f:
                content = f.read().strip()
                if not content:
                    return default_settings

                loaded_data = json.loads(content)
                if not isinstance(loaded_data, dict):
                    return default_settings

                for key in default_settings:
                    if key in loaded_data:
                        default_settings[key] = loaded_data[key]

                return default_settings

        except Exception as e:
            print(f"Ошибка загрузки настроек: {e}")
            return default_settings

    def save_settings(self):
        with open(self.SETTINGS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.settings, f, ensure_ascii=False, indent=2)


    def get_volume(self):
        return self.settings.get('music_volume', 0.5)

    def set_volume(self, volume):
        self.settings['music_volume'] = volume
        self.save_settings()

    def get_game_volume(self):
        return self.settings.get('game_volume', 0.5)

    def set_game_volume(self, volume):
        self.settings['game_volume'] = volume
        self.save_settings()

    def get_music_enabled(self):
        return self.settings.get('music_enabled', True)

    def set_music_enabled(self, enabled):
        self.settings['music_enabled'] = enabled
        self.save_settings()

    def get_selected_age(self):
        return self.settings.get('selected_age', '3-7')

    def set_selected_age(self, age):
        self.settings['selected_age'] = age
        self.save_settings()

settings_manager = SettingsManager()


class MenuScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_music = None
        self.music_playing = settings_manager.get_music_enabled()
        self.setup_ui()
        Clock.schedule_once(self.animate_title, 0.5)
        Clock.schedule_once(self.play_background_music, 0.5)

    def setup_ui(self):
        layout = FloatLayout()

        # ФОН с главного меню
        self.bg = Image(
            source='resours/images/menu_bg.png',
            allow_stretch=True,
            keep_ratio=False,
            size_hint=(1, 1)
        )
        layout.add_widget(self.bg)

        self.title_container = FloatLayout(
            size_hint=(0.9, 0.25),
            pos_hint={'center_x': 0.5, 'top': 0.85}
        )
        layout.add_widget(self.title_container)


        self.game_start_container = FloatLayout(
            size_hint=(0.9, 0.25),
            pos_hint={'center_x': 0.5, 'top': 0.85},
            opacity=0
        )
        layout.add_widget(self.game_start_container)


        self.bunny_image = Image(
            source='resours/images/bunny.png',
            size_hint=(None, None),
            size=(dp(55), dp(55)),
            pos=(0, 0)
        )
        layout.add_widget(self.bunny_image)

        self.create_title_text()


        self.btn = Button(
            background_normal='resours/images/start_btn.png',
            background_down='resours/images/start_btn_pressed.png',
            size_hint=(0.4, 0.1),
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        self.btn.bind(on_press=self.start_game)
        layout.add_widget(self.btn)


        text_container = FloatLayout(
            size_hint=(1, 1),
            pos_hint={'center_x': 0.49, 'center_y': 0.5}
        )


        outline_color = (0.478, 0.804, 0.992, 1)
        outline_positions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dx, dy in outline_positions:
            outline_label = Label(
                text='ИГРАТЬ',
                font_size=14,
                font_name='To Japan',
                color=outline_color,
                pos_hint={'center_x': 0.5 + dx * 0.002, 'center_y': 0.5 + dy * 0.002},
                size_hint=(1, 1)
            )
            text_container.add_widget(outline_label)


        self.btn_label = Label(
            text='[color=FFFFFF]ИГРАТЬ[/color]',
            font_size=14,
            font_name='To Japan',
            markup=True,
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            size_hint=(1, 1)
        )
        text_container.add_widget(self.btn_label)
        layout.add_widget(text_container)


        self.sun_image = Image(
            source='resours/images/sun.png',
            size_hint=(None, None),
            size=(56, 56),
            pos_hint={'right': 0.72, 'center_y': 0.54}
        )
        layout.add_widget(self.sun_image)


        self.setup_bottom_icons(layout)

        self.setup_music_icon(layout)

        self.add_widget(layout)
        Clock.schedule_once(self.position_bunny, 0.1)

    def setup_bottom_icons(self, layout):
        from kivy.metrics import dp

        # Контейнер для иконок
        icons_container = BoxLayout(
            orientation='horizontal',
            size_hint=(None, None),
            size=(dp(200), dp(80)),
            pos_hint={'x': 0.02, 'y': 0.02},
            spacing=dp(30)
        )


        self.settings_icon = Button(
            background_normal='resours/icons/settings_icon.png',
            background_down='resours/icons/settings_icon.png',
            size_hint=(None, None),
            size=(dp(80), dp(80)),
            background_color=(1, 1, 1, 1),
            border=(0, 0, 0, 0)
        )
        self.settings_icon.bind(on_press=self.open_settings)
        icons_container.add_widget(self.settings_icon)


        self.categories_icon = Button(
            background_normal='resours/icons/categories_icon.png',
            background_down='resours/icons/categories_icon.png',
            size_hint=(None, None),
            size=(dp(80), dp(80)),
            background_color=(1, 1, 1, 1),
            border=(0, 0, 0, 0)
        )
        self.categories_icon.bind(on_press=self.open_categories)
        icons_container.add_widget(self.categories_icon)

        layout.add_widget(icons_container)

    def setup_music_icon(self, layout):
        icon_source = 'resours/icons/music_on.png' if self.music_playing else 'resours/icons/music_off.png'
        self.music_image = Image(
            source=icon_source,
            size_hint=(None, None),
            size=(dp(70), dp(70)),
            pos_hint={'right': 0.98, 'y': 0.02}
        )
        self.music_image.bind(on_touch_down=self.on_music_icon_touch)
        layout.add_widget(self.music_image)

    def on_music_icon_touch(self, instance, touch):
        if instance.collide_point(*touch.pos):
            self.toggle_music(instance)
            return True
        return False

    def toggle_music(self, instance):
        if self.background_music:
            if self.music_playing:
                self.background_music.stop()
                self.music_playing = False
                self.music_image.source = 'resours/icons/music_off.png'
                settings_manager.set_music_enabled(False)
            else:
                self.background_music.play()
                self.music_playing = True
                self.music_image.source = 'resours/icons/music_on.png'
                settings_manager.set_music_enabled(True)

    def create_title_text(self):
        self.title_container.clear_widgets()

        outline_color = (0.478, 0.804, 0.992, 1)
        outline_positions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

        for dx, dy in outline_positions:
            outline_label = Label(
                text='   УГАДАЙ\nМЕЛОДИЮ',
                font_size=45,
                font_name='To Japan',
                color=outline_color,
                pos_hint={'center_x': 0.5 + dx * 0.002, 'center_y': 0.5 + dy * 0.002},
                size_hint=(1, 1)
            )
            self.title_container.add_widget(outline_label)


        self.title_label = Label(
            text='[color=FFFFFF]   УГАДАЙ\n[color=FFFFFF]МЕЛОДИЮ[/color]',
            font_size=45,
            font_name='To Japan',
            markup=True,
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            size_hint=(1, 1)
        )
        self.title_container.add_widget(self.title_label)

    def create_game_start_text(self):
        self.game_start_container.clear_widgets()

        outline_color = (0.478, 0.804, 0.992, 1)
        outline_positions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

        for dx, dy in outline_positions:
            outline_label = Label(
                text='      Игра\nначалась!',
                font_size=45,
                font_name='To Japan',
                color=outline_color,
                pos_hint={'center_x': 0.5 + dx * 0.002, 'center_y': 0.5 + dy * 0.002},
                size_hint=(1, 1)
            )
            self.game_start_container.add_widget(outline_label)

        self.game_start_label = Label(
            text='[color=FFFFFF]      Игра\n[color=FFFFFF]началась![/color]',
            font_size=45,
            font_name='To Japan',
            markup=True,
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            size_hint=(1, 1)
        )
        self.game_start_container.add_widget(self.game_start_label)

    def position_bunny(self, dt):
        Clock.schedule_once(self._final_position, 0)

    def _final_position(self, dt):
        container = self.title_container
        m_position_x = container.x + container.width * 0.1
        text_line_y = container.y + container.height * 0.25
        bunny_x = m_position_x - 1.5
        bunny_y = text_line_y - 2
        self.bunny_image.pos = (bunny_x, bunny_y)



    def animate_title(self, dt):
        anim = Animation(opacity=0.5, duration=0.8) + Animation(opacity=1, duration=0.8)
        anim.repeat = True
        anim.start(self.title_label)

    def play_background_music(self, dt):
        music_path = 'resours/music/menu_music.mp3'
        self.background_music = SoundLoader.load(music_path)
        if self.background_music:
            self.background_music.loop = True
            self.background_music.volume = settings_manager.get_volume()


    def stop_music(self):
        if self.background_music and self.music_playing:
            self.background_music.stop()
            self.music_playing = False
            if hasattr(self, 'music_image'):
                self.music_image.source = 'resours/icons/music_off.png'

    def open_settings(self, instance):
        self.manager.current = 'settings'

    def open_categories(self, instance):
        self.manager.current = 'categories'

    def start_game(self, instance):
        self.stop_music()
        anim_btn = Animation(size_hint=(0.35, 0.09), duration=0.1) + \
                   Animation(size_hint=(0.4, 0.1), duration=0.1)
        anim_btn.start(self.btn)

        anim_bunny = Animation(opacity=0, duration=0.5)
        anim_bunny.start(self.bunny_image)

        if len(self.game_start_container.children) == 0:
            self.create_game_start_text()

        Animation(opacity=0, duration=0.5).start(self.title_container)
        self.game_start_container.opacity = 0
        Animation(opacity=1, duration=0.8, t='out_back').start(self.game_start_container)

        anim_new_text = Animation(font_size=48, duration=0.8) + \
                        Animation(font_size=45, duration=0.8)
        anim_new_text.repeat = True
        anim_new_text.start(self.game_start_label)

        Clock.schedule_once(self.go_to_game, 2.0)

    def go_to_game(self, dt):
        selected_age = settings_manager.get_selected_age()

        game_screen = self.manager.get_screen('game')
        game_screen.selected_age = selected_age
        self.manager.current = 'game'

        self.title_container.opacity = 1
        self.game_start_container.opacity = 0
        self.bunny_image.opacity = 1
        self.title_label.font_size = 45
        self.game_start_label.font_size = 45
        Clock.schedule_once(self.position_bunny, 0)

    def on_enter(self):
        self.music_playing = settings_manager.get_music_enabled()

        if self.background_music:
            if self.music_playing:
                if self.background_music.state != 'play':
                    self.background_music.play()
                self.music_image.source = 'resours/icons/music_on.png'
            else:
                self.music_image.source = 'resours/icons/music_off.png'
            self.background_music.volume = settings_manager.get_volume()
        Clock.schedule_once(self.position_bunny, 0.1)


class CategoriesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.selected_age = settings_manager.get_selected_age()
        self.setup_ui()

    def setup_ui(self):
        self.layout = FloatLayout()

        self.bg = Image(
            source='resours/images/menu_bg.png',
            size_hint=(1, 1),
            allow_stretch=True,
            keep_ratio=False
        )
        self.layout.add_widget(self.bg)

        self.title_container = FloatLayout(
            size_hint=(0.9, 0.15),
            pos_hint={'center_x': 0.5, 'top': 0.95}
        )

        self.update_title()
        self.layout.add_widget(self.title_container)

        self.age_container = BoxLayout(
            orientation='vertical',
            size_hint=(0.8, 0.25),  # уменьшили высоту контейнера
            pos_hint={'center_x': 0.5, 'center_y': 0.6},  # было 0.65, стало 0.6 (ниже)
            spacing=dp(15),
            padding=[dp(20), dp(20), dp(20), dp(20)]
        )
        self.layout.add_widget(self.age_container)

        self.description_container = BoxLayout(
            orientation='vertical',
            size_hint=(0.85, 0.2),
            pos_hint={'center_x': 0.5, 'center_y': 0.35},
            spacing=10,
            padding=[10, 10, 10, 10]
        )

        self.description_label = Label(
            text=self.get_age_description(self.selected_age),
            font_size=18,  # было 16
            color=(1, 1, 1, 0.9),
            halign='center',
            valign='middle',
            size_hint=(1, 1),
            markup=True  # ← ДОБАВЬТЕ ЭТУ СТРОКУ!
        )
        self.description_label.bind(size=self.description_label.setter('text_size'))
        self.description_container.add_widget(self.description_label)
        self.layout.add_widget(self.description_container)

        self.back_btn = Button(
            text='Назад',
            size_hint=(0.4, 0.08),
            pos_hint={'center_x': 0.5, 'y': 0.05},
            background_color=(0.3, 0.3, 0.3, 0.8),
            color=(1, 1, 1, 1),
            font_name='To Japan',
            font_size=18
        )
        self.back_btn.bind(on_press=self.go_back)
        self.layout.add_widget(self.back_btn)

        self.add_widget(self.layout)
        self.show_age_selection()

    def update_title(self):
        self.title_container.clear_widgets()

        outline_color = (0.478, 0.804, 0.992, 1)
        outline_positions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

        title_text = '  ВЫБОР\nВОЗРАСТА'

        for dx, dy in outline_positions:
            outline_label = Label(
                text=title_text,
                font_size=45,
                font_name='To Japan',
                color=outline_color,
                pos_hint={'center_x': 0.5 + dx * 0.002, 'center_y': 0.5 + dy * 0.002},
                size_hint=(1, 1)
            )
            self.title_container.add_widget(outline_label)

        title_label = Label(
            text='[color=FFFFFF]  ВЫБОР\nВОЗРАСТА[/color]',
            font_size=45,
            font_name='To Japan',
            markup=True,
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            size_hint=(1, 1)
        )
        self.title_container.add_widget(title_label)

    def get_age_description(self, age):
        if age == '0-3':
            return "[size=30]Возраст 0-3 года:[/size]\n• Мультфильмы\n• Цвета\n• Цифры\n\n[size=18][/size]"
        else:
            return "[size=30]Возраст 3-7 лет:[/size]\n• Английский\n• Французский\n• Музыкальные инструменты\n\n[size=18][/size]"

    def show_age_selection(self):
        self.age_container.clear_widgets()

        ages_buttons_layout = BoxLayout(
            orientation='vertical',
            size_hint=(1, 1),
            spacing=dp(15)
        )

        btn_0_3 = Button(
            text='0-3 ГОДА',
            size_hint=(1, 0.2),  # было 0.45, стало 0.4 (меньше)
            background_color=(0.3, 0.6, 0.8, 0.9) if self.selected_age == '0-3' else (0.3, 0.3, 0.3, 0.8),
            font_name='To Japan',
            font_size=dp(24)  # чуть уменьшили шрифт
        )
        btn_0_3.age = '0-3'
        btn_0_3.bind(on_press=self.select_age)
        ages_buttons_layout.add_widget(btn_0_3)

        btn_3_7 = Button(
            text='3-7 ЛЕТ',
            size_hint=(1, 0.2),  # было 0.45, стало 0.4 (меньше)
            background_color=(0.3, 0.6, 0.8, 0.9) if self.selected_age == '3-7' else (0.3, 0.3, 0.3, 0.8),
            font_name='To Japan',
            font_size=dp(24)  # чуть уменьшили шрифт
        )
        btn_3_7.age = '3-7'
        btn_3_7.bind(on_press=self.select_age)
        ages_buttons_layout.add_widget(btn_3_7)

        self.age_container.add_widget(ages_buttons_layout)

    def select_age(self, instance):
        """Выбор возраста"""
        self.selected_age = instance.age
        settings_manager.set_selected_age(self.selected_age)

        # Анимация выбора
        anim = Animation(background_color=(0.4, 0.7, 0.9, 1), duration=0.3) + \
               Animation(background_color=(0.3, 0.6, 0.8, 0.9), duration=0.3)
        anim.start(instance)

        self.description_label.text = self.get_age_description(self.selected_age)

        for child in self.age_container.children[0].children:
            if hasattr(child, 'age') and child.age != self.selected_age:
                child.background_color = (0.3, 0.3, 0.3, 0.8)

    def go_back(self, instance):
        self.manager.current = 'menu'

    def on_enter(self):
        self.selected_age = settings_manager.get_selected_age()
        self.show_age_selection()
        self.description_label.text = self.get_age_description(self.selected_age)


class SettingsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.menu_volume = settings_manager.get_volume()
        self.game_volume = settings_manager.get_game_volume()
        self.setup_ui()

    def setup_ui(self):
        layout = FloatLayout()

        bg = Image(
            source='resours/images/menu_bg.png',
            size_hint=(1, 1),
            allow_stretch=True,
            keep_ratio=False
        )
        layout.add_widget(bg)

        title_container = FloatLayout(
            size_hint=(0.9, 0.15),
            pos_hint={'center_x': 0.5, 'top': 0.95}
        )

        outline_color = (0.478, 0.804, 0.992, 1)
        outline_positions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

        for dx, dy in outline_positions:
            outline_label = Label(
                text='НАСТРОЙКИ',
                font_size=40,
                font_name='To Japan',
                color=outline_color,
                pos_hint={'center_x': 0.5 + dx * 0.002, 'center_y': 0.5 + dy * 0.002},
                size_hint=(1, 1)
            )
            title_container.add_widget(outline_label)

        title_label = Label(
            text='[color=FFFFFF]НАСТРОЙКИ[/color]',
            font_size=40,
            font_name='To Japan',
            markup=True,
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            size_hint=(1, 1)
        )
        title_container.add_widget(title_label)
        layout.add_widget(title_container)

        content_container = BoxLayout(
            orientation='vertical',
            size_hint=(0.8, 0.4),
            pos_hint={'center_x': 0.5, 'center_y': 0.55},
            spacing=30,
            padding=[20, 20, 20, 20]
        )

        menu_volume_container = BoxLayout(
            orientation='vertical',
            size_hint=(1, 0.4),
            spacing=5
        )

        menu_volume_label = Label(
            text='[color=FFFFFF]Громкость меню:[/color]',
            font_size=20,
            font_name='To Japan',
            markup=True,
            size_hint=(1, 0.3),
            halign='center'
        )
        menu_volume_container.add_widget(menu_volume_label)

        self.menu_volume_slider = Slider(
            min=0,
            max=1,
            value=self.menu_volume,
            size_hint=(1, 0.4),
            cursor_size=(25, 25),
            background_width=6,
            value_track=True,
            value_track_color=(0.2, 0.6, 0.8, 1)
        )
        self.menu_volume_slider.bind(value=self.on_menu_volume_change)
        menu_volume_container.add_widget(self.menu_volume_slider)

        self.menu_volume_value_label = Label(
            text=f'{int(self.menu_volume * 100)}%',
            font_size=18,
            color=(1, 1, 1, 1),
            size_hint=(1, 0.2),
            halign='center'
        )
        menu_volume_container.add_widget(self.menu_volume_value_label)

        game_volume_container = BoxLayout(
            orientation='vertical',
            size_hint=(1, 0.4),
            spacing=5
        )

        game_volume_label = Label(
            text='[color=FFFFFF]Громкость игры:[/color]',
            font_size=20,
            font_name='To Japan',
            markup=True,
            size_hint=(1, 0.3),
            halign='center'
        )
        game_volume_container.add_widget(game_volume_label)

        self.game_volume_slider = Slider(
            min=0,
            max=1,
            value=self.game_volume,
            size_hint=(1, 0.4),
            cursor_size=(25, 25),
            background_width=6,
            value_track=True,
            value_track_color=(0.2, 0.6, 0.8, 1)
        )
        self.game_volume_slider.bind(value=self.on_game_volume_change)
        game_volume_container.add_widget(self.game_volume_slider)

        self.game_volume_value_label = Label(
            text=f'{int(self.game_volume * 100)}%',
            font_size=18,
            color=(1, 1, 1, 1),
            size_hint=(1, 0.2),
            halign='center'
        )
        game_volume_container.add_widget(self.game_volume_value_label)

        content_container.add_widget(menu_volume_container)
        content_container.add_widget(game_volume_container)

        layout.add_widget(content_container)

        back_btn = Button(
            text='Назад',
            size_hint=(0.4, 0.08),
            pos_hint={'center_x': 0.5, 'y': 0.05},
            background_color=(0.3, 0.3, 0.3, 0.8),
            color=(1, 1, 1, 1),
            font_name='To Japan',
            font_size=18
        )
        back_btn.bind(on_press=self.go_back)
        layout.add_widget(back_btn)

        self.add_widget(layout)

    def on_menu_volume_change(self, instance, value):
        self.menu_volume = value
        self.menu_volume_value_label.text = f'{int(value * 100)}%'
        settings_manager.set_volume(value)
        menu_screen = self.manager.get_screen('menu')
        if hasattr(menu_screen, 'background_music') and menu_screen.background_music:
            menu_screen.background_music.volume = value

    def on_game_volume_change(self, instance, value):
        self.game_volume = value
        self.game_volume_value_label.text = f'{int(value * 100)}%'
        settings_manager.set_game_volume(value)

    def go_back(self, instance):
        self.manager.current = 'menu'


class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.selected_age = None
        self.selected_mode = None
        self.current_song = None
        self.correct_answer = 0
        self.score = 0
        self.lives = 3
        self.max_lives = 3
        self.time_left = 30
        self.game_music = None
        self.sound = None
        self.timer_event = None

        self.songs_in_category = []
        self.completed_songs = []
        self.perfect_completion = True
        self.progress_label = None
        self.life_images = []
        self.used_images_in_round = set()
        self.max_result = 9
        self.load_game_data()
        self.setup_ui()

    def load_game_data(self):
        self.game_data = {
            '0-3': {
                'cartoons': [
                    {'name': 'БАРБОСКИНЫ', 'sound': 'resours/music/barbosi.mp3',
                     'image': 'resours/cartoons/barbosi.png'},
                    {'name': 'СМЕШАРИКИ', 'sound': 'resours/music/smeshariki.mp3',
                     'image': 'resours/cartoons/smeshariki.png'},
                    {'name': 'ФИКСИКИ', 'sound': 'resours/music/fixiki.mp3',
                     'image': 'resours/cartoons/fixiki.png'},
                    {'name': 'ТРИ КОТА', 'sound': 'resours/music/three_cats.mp3',
                     'image': 'resours/cartoons/three_cats.png'},
                    {'name': 'ЛУНТИК', 'sound': 'resours/music/luntik.mp3',
                     'image': 'resours/cartoons/luntik.png'},
                    {'name': 'МАША И МЕДВЕДЬ', 'sound': 'resours/music/masha.mp3',
                     'image': 'resours/cartoons/masha.png'},
                    {'name': 'РОЗОВАЯ ПАНТЕРА', 'sound': 'resours/music/pink.mp3',
                     'image': 'resours/cartoons/pink.png'},
                    {'name': 'МИМИШКИ', 'sound': 'resours/music/mimishki.mp3',
                     'image': 'resours/cartoons/mimishki.png'},
                    {'name': 'СИНИЙ ТРАКТОР', 'sound': 'resours/music/traktor.mp3',
                     'image': 'resours/cartoons/traktor.png'}
                ],
                'colors': [
                    {'name': 'КРАСНЫЙ', 'sound': 'resours/music/red.MP3',
                     'image': 'resours/colors/red.png'},
                    {'name': 'ГОЛУБОЙ', 'sound': 'resours/music/blue.MP3',
                     'image': 'resours/colors/blue.png'},
                    {'name': 'ЖЁЛТЫЙ', 'sound': 'resours/music/yellow.MP3',
                     'image': 'resours/colors/yellow.png'},
                    {'name': 'ЗЕЛЁНЫЙ', 'sound': 'resours/music/green.MP3',
                     'image': 'resours/colors/green.png'},
                    {'name': 'РОЗОВЫЙ', 'sound': 'resours/music/pinkX.MP3',
                     'image': 'resours/colors/pinkX.png'},
                    {'name': 'СЕРЫЙ', 'sound': 'resours/music/grey.MP3',
                     'image': 'resours/colors/grey.png'},
                    {'name': 'КОРИЧНЕВЫЙ', 'sound': 'resours/music/brown.MP3',
                     'image': 'resours/colors/brown.png'},
                    {'name': 'БЕЛЫЙ', 'sound': 'resours/music/white.MP3',
                     'image': 'resours/colors/white.png'}
                ],
                'numbers': [
                    {'name': 'ОДИН', 'sound': 'resours/music/1.mp3',
                     'image': 'resours/numbers/1.png'},
                    {'name': 'ДВА', 'sound': 'resours/music/2.mp3',
                     'image': 'resours/numbers/2.png'},
                    {'name': 'ТРИ', 'sound': 'resours/music/3.mp3',
                     'image': 'resours/numbers/3.png'},
                    {'name': 'ЧЕТЫРЕ', 'sound': 'resours/music/4.mp3',
                     'image': 'resours/numbers/4.png'},
                    {'name': 'ПЯТЬ', 'sound': 'resours/music/5.mp3',
                     'image': 'resours/numbers/5.png'},
                    {'name': 'ШЕСТЬ', 'sound': 'resours/music/6.mp3',
                     'image': 'resours/numbers/6.png'},
                    {'name': 'СЕМЬ', 'sound': 'resours/music/7.mp3',
                     'image': 'resours/numbers/7.png'},
                    {'name': 'ВОСЕМЬ', 'sound': 'resours/music/8.mp3',
                     'image': 'resours/numbers/8.png'},
                    {'name': 'ДЕВЯТЬ', 'sound': 'resours/music/9.mp3',
                     'image': 'resours/numbers/9.png'}
                ]
            },
            '3-7': {
                'animalsEng': [
                    {'name': 'BALL', 'sound': 'resours/music/ball.mp3',
                     'image': 'resours/animalsEng/ball.png'},
                    {'name': 'WOLF', 'sound': 'resours/music/wolf.mp3',
                     'image': 'resours/animalsEng/wolf.png'},
                    {'name': 'FOX', 'sound': 'resours/music/fox.mp3',
                     'image': 'resours/animalsEng/fox.png'},
                    {'name': 'MOTHER', 'sound': 'resours/music/mother.mp3',
                     'image': 'resours/animalsEng/mother.png'},
                    {'name': 'DOLL', 'sound': 'resours/music/doll.mp3',
                     'image': 'resours/animalsEng/doll.png'},
                    {'name': 'FISH', 'sound': 'resours/music/fish.mp3',
                     'image': 'resours/animalsEng/fish.png'},
                    {'name': 'MILK', 'sound': 'resours/music/milk.mp3',
                     'image': 'resours/animalsEng/milk.png'},
                    {'name': 'TWO', 'sound': 'resours/music/two.mp3',
                     'image': 'resours/animalsEng/two.png'},
                    {'name': 'THREE', 'sound': 'resours/music/three.mp3',
                     'image': 'resours/animalsEng/three.png'}
                ],
                'animalsFr': [
                    {'name': 'ELEPHANT', 'sound': 'resours/music/elephant.mp3',
                     'image': 'resours/animalsFr/elephant.png'},
                    {'name': 'BLANC', 'sound': 'resours/music/blanc.mp3',
                     'image': 'resours/animalsFr/blanc.png'},
                    {'name': 'BALLON', 'sound': 'resours/music/ballon.mp3',
                     'image': 'resours/animalsFr/ballon.png'},
                    {'name': 'LION', 'sound': 'resours/music/lion.mp3',
                     'image': 'resours/animalsFr/lion.png'},
                    {'name': 'FOOTBALL', 'sound': 'resours/music/football.mp3',
                     'image': 'resours/animalsFr/football.png'},
                    {'name': 'HOCKEY', 'sound': 'resours/music/hockey.mp3',
                     'image': 'resours/animalsFr/hockey.png'},
                    {'name': 'BILLET', 'sound': 'resours/music/billet.mp3',
                     'image': 'resours/animalsFr/billet.png'},
                    {'name': 'JEAN', 'sound': 'resours/music/jean.mp3',
                     'image': 'resours/animalsFr/jean.png'},
                    {'name': 'BOXE', 'sound': 'resours/music/boxe.mp3',
                     'image': 'resours/animalsFr/boxe.png'}
                ],
                'instruments': [
                    {'name': 'DRUMS', 'sound': 'resours/music/barabani.mp3',
                     'image': 'resours/instruments/barabani.png'},
                    {'name': 'GUITAR', 'sound': 'resours/music/gitar.mp3',
                     'image': 'resours/instruments/gitar.png'},
                    {'name': 'VIOLIN', 'sound': 'resours/music/skripka.mp3',
                     'image': 'resours/instruments/skripka.png'},
                    {'name': 'TRUMPET', 'sound': 'resours/music/truba.mp3',
                     'image': 'resours/instruments/truba.png'},
                    {'name': 'PIANO', 'sound': 'resours/music/piano.mp3',
                     'image': 'resours/instruments/piano.png'},
                    {'name': 'FLUTE', 'sound': 'resours/music/fleyta.mp3',
                     'image': 'resours/instruments/fleyta.png'},
                    {'name': 'MARACAS', 'sound': 'resours/music/marakasi.mp3',
                     'image': 'resours/instruments/marakasi.png'}
                ]
            }
        }

        self.category_images = {
            'animalsEng': 'resours/categories/animalsEng.png',
            'animalsFr': 'resours/categories/animalsFr.png',
            'colors': 'resours/categories/colors.png',
            'numbers': 'resours/categories/numbers.png',
            'cartoons': 'resours/categories/cartoons.png',
            'instruments': 'resours/categories/instruments.png'
        }

    def setup_ui(self):
        self.layout = FloatLayout()
        self.bg = Image(source='resours/images/menu_bg.png', size_hint=(1, 1))
        self.layout.add_widget(self.bg)
        self.add_widget(self.layout)

    def on_enter(self):
        if not self.selected_age:
            self.selected_age = settings_manager.get_selected_age()
        self.show_category_selection()

    def show_category_selection(self):
        self.layout.clear_widgets()
        self.layout.add_widget(self.bg)

        title_container = FloatLayout(
            size_hint=(0.9, 0.15),
            pos_hint={'center_x': 0.5, 'top': 0.95}
        )

        outline_color = (0.478, 0.804, 0.992, 1)
        outline_positions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

        for dx, dy in outline_positions:
            outline_label = Label(
                text=' ВЫБЕРИ \nКАТЕГОРИЮ',
                font_size=45,
                font_name='To Japan',
                color=outline_color,
                pos_hint={'center_x': 0.5 + dx * 0.002, 'center_y': 0.5 + dy * 0.002},
                size_hint=(1, 1)
            )
            title_container.add_widget(outline_label)

        title_label = Label(
            text='[color=FFFFFF] ВЫБЕРИ \nКАТЕГОРИЮ[/color]',
            font_size=45,
            font_name='To Japan',
            markup=True,
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            size_hint=(1, 1)
        )
        title_container.add_widget(title_label)
        self.layout.add_widget(title_container)

        if self.selected_age == '0-3':
            categories = [
                {'id': 'cartoons', 'name': 'МУЛЬТФИЛЬМЫ'},
                {'id': 'colors', 'name': 'ЦВЕТА'},
                {'id': 'numbers', 'name': 'ЦИФРЫ'}
            ]
        else:
            categories = [
                {'id': 'animalsEng', 'name': 'АНГЛИЙСКИЙ'},
                {'id': 'animalsFr', 'name': 'ФРАНЦУЗСКИЙ'},
                {'id': 'instruments', 'name': 'ИНСТРУМЕНТЫ'}
            ]

        top_left_btn = Button(
            background_normal=self.category_images.get(categories[0]['id'], ''),
            background_down=self.category_images.get(categories[0]['id'], ''),
            size_hint=(0.35, 0.2),
            pos_hint={'x': 0.09, 'top': 0.7},
            background_color=(1, 1, 1, 1),
            border=(0, 0, 0, 0)
        )
        top_left_btn.category_id = categories[0]['id']
        top_left_btn.bind(on_press=self.select_game_category)
        self.layout.add_widget(top_left_btn)

        top_right_btn = Button(
            background_normal=self.category_images.get(categories[1]['id'], ''),
            background_down=self.category_images.get(categories[1]['id'], ''),
            size_hint=(0.35, 0.2),
            pos_hint={'right': 0.9, 'top': 0.7},
            background_color=(1, 1, 1, 1),
            border=(0, 0, 0, 0)
        )
        top_right_btn.category_id = categories[1]['id']
        top_right_btn.bind(on_press=self.select_game_category)
        self.layout.add_widget(top_right_btn)

        bottom_btn = Button(
            background_normal=self.category_images.get(categories[2]['id'], ''),
            background_down=self.category_images.get(categories[2]['id'], ''),
            size_hint=(0.35, 0.2),
            pos_hint={'center_x': 0.5, 'y': 0.25},
            background_color=(1, 1, 1, 1),
            border=(0, 0, 0, 0)
        )
        bottom_btn.category_id = categories[2]['id']
        bottom_btn.bind(on_press=self.select_game_category)
        self.layout.add_widget(bottom_btn)

        back_btn = Button(
            text='В меню',
            size_hint=(0.4, 0.08),
            pos_hint={'center_x': 0.5, 'y': 0.05},
            background_color=(0.3, 0.3, 0.3, 0.8),
            color=(1, 1, 1, 1),
            font_name='To Japan',
            font_size=18
        )
        back_btn.bind(on_press=self.go_to_menu)
        self.layout.add_widget(back_btn)

    def select_game_category(self, instance):
        self.selected_mode = instance.category_id
        self.songs_in_category = self.game_data[self.selected_age][self.selected_mode].copy()
        self.completed_songs = []
        self.perfect_completion = True
        self.lives = self.max_lives
        self.score = 0
        self.max_result = 9


        current_size_hint = instance.size_hint
        anim = Animation(size_hint=(current_size_hint[0] * 0.85, current_size_hint[1] * 0.85), duration=0.2) + \
               Animation(size_hint=(current_size_hint[0], current_size_hint[1]), duration=0.2)
        anim.start(instance)

        Clock.schedule_once(lambda dt: self.start_game(), 0.5)

    def start_game(self):
        self.show_game_ui()
        Clock.schedule_once(self.start_new_round, 0.5)

    def show_game_ui(self):
        from kivy.metrics import dp
        self.layout.clear_widgets()

        self.bg = Image(
            source='resours/images/menu_bg.png',
            allow_stretch=True,
            keep_ratio=False,
            size_hint=(1, 1)
        )
        self.layout.add_widget(self.bg)


        lives_container = BoxLayout(
            orientation='horizontal',
            size_hint=(None, None),
            size=(dp(200), dp(60)),
            pos_hint={'x': 0.02, 'top': 0.98},
            spacing=dp(5)
        )

        self.life_images = []
        for i in range(self.max_lives):
            life_img = Image(
                source='resours/images/heart.png',
                size_hint=(None, None),
                size=(dp(50), dp(50))
            )
            self.life_images.append(life_img)
            lives_container.add_widget(life_img)
        self.layout.add_widget(lives_container)


        self.image_buttons = []
        positions = [
            {'center_x': 0.25, 'center_y': 0.65},  # левая верхняя
            {'center_x': 0.75, 'center_y': 0.65},  # правая верхняя
            {'center_x': 0.25, 'center_y': 0.35},  # левая нижняя
            {'center_x': 0.75, 'center_y': 0.35}  # правая нижняя
        ]

        for i in range(4):
            btn = Button(
                background_normal='',
                size_hint=(0.35, 0.25),
                pos_hint=positions[i],
                background_color=(1, 1, 1, 1),
                border=(0, 0, 0, 0)
            )
            btn.index = i
            btn.bind(on_press=lambda instance, idx=i: self.check_answer(idx))
            self.image_buttons.append(btn)
            self.layout.add_widget(btn)

        timer_container = FloatLayout(
            size_hint=(None, None),
            size=(dp(200), dp(90)),  # было (140, 60), стало (180, 80)
            pos_hint={'center_x': 0.47, 'top': 0.88}
        )

        outline_color = (0.478, 0.804, 0.992, 1)

        timer_text = f'⏱ {self.time_left}'

        outline_positions = [
            (-dp(3), -dp(3)), (dp(3), -dp(3)), (-dp(3), dp(3)), (dp(3), dp(3)),
            (-dp(3), 0), (dp(3), 0), (0, -dp(3)), (0, dp(3))
        ]

        for dx, dy in outline_positions:
            outline_label = Label(
                text=timer_text,
                font_size=dp(42),  # было 32, стало 42
                font_name='To Japan',
                color=outline_color,
                pos_hint={'center_x': 0.5, 'center_y': 0.5},
                size_hint=(1, 1),
                halign='center',
                valign='middle'
            )
            outline_label.x += dx
            outline_label.y += dy
            timer_container.add_widget(outline_label)

        self.timer_label = Label(
            text=timer_text,
            font_size=dp(42),  # было 32, стало 42
            font_name='To Japan',
            color=(1, 1, 1, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            size_hint=(1, 1),
            halign='center',
            valign='middle'
        )
        timer_container.add_widget(self.timer_label)

        self.timer_container = timer_container
        self.layout.add_widget(timer_container)

        back_btn = Button(
            text='Назад',
            size_hint=(0.3, 0.06),
            pos_hint={'center_x': 0.5, 'y': 0.03},
            background_color=(0.3, 0.3, 0.3, 0.8),
            color=(1, 1, 1, 1),
            font_name='To Japan',
            font_size=dp(18)
        )
        back_btn.bind(on_press=self.exit_to_category_selection)
        self.layout.add_widget(back_btn)

    def update_lives_display(self):
        for i, life_img in enumerate(self.life_images):
            if i < self.lives:
                if life_img.opacity == 0:
                    Animation(opacity=1, duration=0.3).start(life_img)
            else:
                if life_img.opacity == 1:
                    anim = Animation(opacity=0, duration=0.5)
                    anim.start(life_img)

    def start_new_round(self, dt):
        if not self.selected_age or not self.selected_mode:
            return

        if self.lives == 3:  # 0 ошибок
            self.max_result = 9
        elif self.lives == 2:  # 1 ошибка
            self.max_result = 8
        elif self.lives == 1:  # 2 ошибки
            self.max_result = 7
        else:
            self.max_result = 0

        if len(self.completed_songs) >= self.max_result:
            self.show_category_completion()
            return

        if not hasattr(self, 'skipped_songs'):
            self.skipped_songs = []

        self.used_images_in_round = set()

        all_songs = self.game_data[self.selected_age][self.selected_mode]

        completed_names = [song['name'] for song in self.completed_songs]
        skipped_names = [song['name'] for song in self.skipped_songs]

        available_songs = [song for song in all_songs
                           if song['name'] not in completed_names
                           and song['name'] not in skipped_names]

        print(f"Доступно для угадывания: {len(available_songs)} песен")
        print(f"Угадано: {len(self.completed_songs)}, Пропущено: {len(self.skipped_songs)}")

        if len(available_songs) == 0:
            self.show_category_completion()
            return

        selected_songs = []
        correct_song = random.choice(available_songs)
        selected_songs.append(correct_song)
        self.used_images_in_round.add(correct_song['image'])
        other_songs = [song for song in all_songs if song['name'] != correct_song['name']]
        random.shuffle(other_songs)

        for song in other_songs:
            if len(selected_songs) >= 4:
                break
            if song['image'] not in self.used_images_in_round:
                selected_songs.append(song)
                self.used_images_in_round.add(song['image'])

        if len(selected_songs) < 4:
            all_songs_shuffled = all_songs.copy()
            random.shuffle(all_songs_shuffled)
            for song in all_songs_shuffled:
                if len(selected_songs) >= 4:
                    break
                if song['image'] not in self.used_images_in_round:
                    selected_songs.append(song)
                    self.used_images_in_round.add(song['image'])

        random.shuffle(selected_songs)

        found = False
        for i, song in enumerate(selected_songs):
            if song['name'] == correct_song['name']:
                self.correct_answer = i
                self.current_song = song
                found = True
                break

        if not found:
            self.correct_answer = 0
            self.current_song = selected_songs[0]

        for i, btn in enumerate(self.image_buttons):
            song = selected_songs[i]
            btn.song_data = song
            if song.get('image'):
                btn.background_normal = song['image']
                btn.background_down = song['image']
                btn.disabled = False
                btn.opacity = 1


        self.time_left = 30
        self.update_timer_display()

        if self.timer_event:
            self.timer_event.cancel()

        self.start_timer()
        Clock.schedule_once(lambda dt: self.play_current_song_auto(), 0.5)

    def check_answer(self, answer_index):
        if self.timer_event:
            self.timer_event.cancel()

        if self.sound and self.sound.state == 'play':
            self.sound.stop()

        is_correct = (answer_index == self.correct_answer)

        if is_correct:
            # Добавляем песню в угаданные
            current_song_name = self.current_song['name']
            completed_names = [song['name'] for song in self.completed_songs]

            if current_song_name not in completed_names:
                self.completed_songs.append(self.current_song)


            Animation(size_hint=(0.33, 0.23), duration=0.2).start(self.image_buttons[answer_index])
            Clock.schedule_once(lambda dt:
                                Animation(size_hint=(0.35, 0.25), duration=0.1).start(self.image_buttons[answer_index]),
                                0.2)

            correct_button = self.image_buttons[answer_index]
            original_correct_color = correct_button.background_color
            correct_button.background_color = (0.2, 0.8, 0.2, 0.5)  # ЗЕЛЕНЫЙ
            Clock.schedule_once(lambda dt: self.restore_button_color(answer_index, original_correct_color), 1.0)

            if self.lives == 3:
                self.max_result = 9
            elif self.lives == 2:
                self.max_result = 8
            elif self.lives == 1:
                self.max_result = 7

            if len(self.completed_songs) >= self.max_result or len(self.completed_songs) == len(self.songs_in_category):
                print(f"✓ Достигнут результат: {len(self.completed_songs)}/{self.max_result}")
                Clock.schedule_once(lambda dt: self.show_category_completion(), 1.5)
                return
            else:
                Clock.schedule_once(lambda dt: self.start_new_round(0), 2)
        else:
            self.lives -= 1
            self.perfect_completion = False
            self.update_lives_display()

            if not hasattr(self, 'skipped_songs'):
                self.skipped_songs = []

            if self.current_song['name'] not in [s['name'] for s in self.skipped_songs]:
                self.skipped_songs.append(self.current_song)
                print(f"✗ Песня пропущена: {self.current_song['name']}")

            Animation(size_hint=(0.33, 0.23), duration=0.2).start(self.image_buttons[answer_index])
            Clock.schedule_once(lambda dt:
                                Animation(size_hint=(0.35, 0.25), duration=0.1).start(self.image_buttons[answer_index]),
                                0.2)


            wrong_button = self.image_buttons[answer_index]
            original_wrong_color = wrong_button.background_color
            wrong_button.background_color = (0.8, 0.2, 0.2, 0.5)
            Clock.schedule_once(lambda dt: self.restore_button_color(answer_index, original_wrong_color), 1.0)


            correct_button = self.image_buttons[self.correct_answer]
            original_correct_color = correct_button.background_color
            correct_button.background_color = (0.2, 0.8, 0.2, 0.5)
            Clock.schedule_once(lambda dt: self.restore_button_color(self.correct_answer, original_correct_color), 1.0)


            if self.lives <= 0:
                self.update_lives_display()
                Clock.schedule_once(lambda dt: self.game_over(0), 1.5)
            else:
                if self.lives == 2:
                    self.max_result = 8
                elif self.lives == 1:
                    self.max_result = 7

                if len(self.completed_songs) >= self.max_result:
                    Clock.schedule_once(lambda dt: self.show_category_completion(), 1.5)
                else:
                    Clock.schedule_once(lambda dt: self.start_new_round(0), 2)

    def restore_button_color(self, index, original_color):
        if index < len(self.image_buttons):
            self.image_buttons[index].background_color = original_color

    def show_category_completion(self):
        self.layout.clear_widgets()
        self.layout.add_widget(self.bg)

        total_songs = len(self.songs_in_category)
        guessed = len(self.completed_songs)


        if self.lives == 3 and self.perfect_completion and guessed == 9:
            reward_image = Image(
                source='resours/rewards/fireworks.gif',
                size_hint=(0.8, 0.5),
                pos_hint={'center_x': 0.5, 'center_y': 0.6},
                anim_delay=0.05
            )
            self.layout.add_widget(reward_image)
            reward_text = f' УМНИЦА!'
            result_type = 'perfect'
        elif self.lives == 2 and guessed == 8:
            reward_image = Image(
                source='resours/rewards/ygy.gif',
                size_hint=(0.8, 0.6),
                pos_hint={'center_x': 0.5, 'center_y': 0.6},
                keep_ratio=True,
                anim_delay=0.05
            )
            self.layout.add_widget(reward_image)
            reward_text = f'ОТЛИЧНО!'
            result_type = 'good'
        elif self.lives == 1 and guessed == 7:
            reward_image = Image(
                source='resours/rewards/ygy.gif',
                size_hint=(0.8, 0.6),
                pos_hint={'center_x': 0.5, 'center_y': 0.6},
                keep_ratio=True,
                anim_delay=0.05
            )
            self.layout.add_widget(reward_image)
            reward_text = f'ХОРОШО!'
            result_type = 'normal'  # Голубой цвет
        elif self.lives == 0:
            reward_image = Image(
                source='resours/rewards/game_over.gif',
                size_hint=(0.8, 0.5),
                pos_hint={'center_x': 0.5, 'center_y': 0.6},
                anim_delay=0.05
            )
            self.layout.add_widget(reward_image)
            reward_text = f'ИГРА \nОКОНЧЕНА'
            result_type = 'gameover'
        else:
            reward_text = f'УГАДАНО: {guessed}/{total_songs}'
            result_type = 'normal'

        text_container = self.create_fancy_text(
            text=reward_text,
            result_type=result_type,
            font_size=32
        )


        if self.lives == 0 or (self.lives == 3 and guessed == 9) or (self.lives == 2 and guessed == 8) or (
                self.lives == 1 and guessed == 7):
            if self.lives == 3 and guessed == 9:
                text_container.pos_hint = {'center_x': 0.5,
                                           'center_y': 0.35}
            else:
                text_container.pos_hint = {'center_x': 0.5, 'center_y': 0.38}
        else:
            text_container.pos_hint = {'center_x': 0.5, 'center_y': 0.5}

        self.layout.add_widget(text_container)


        again_btn = Button(
            text='Еще раз',
            size_hint=(0.4, 0.08),
            pos_hint={'center_x': 0.5, 'y': 0.05},
            background_color=(0.2, 0.6, 0.8, 1),
            color=(1, 1, 1, 1),
            font_name='To Japan',
            font_size=18
        )
        again_btn.bind(on_press=self.restart_game)
        self.layout.add_widget(again_btn)

    def create_fancy_text(self, text, result_type='normal', font_size=36):
        text_container = FloatLayout(
            size_hint=(0.9, 0.2),
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )

        if result_type == 'perfect':
            base_color = (1, 0.9, 0, 1)  # Желтый
            outline_color = (1, 0.5, 0, 1)  # Оранжевый
        elif result_type == 'good':
            base_color = (0.478, 0.804, 0.992, 1)  # Голубой
            outline_color = (0.2, 0.4, 0.8, 1)  # Синий
        elif result_type == 'gameover':
            base_color = (1, 0.3, 0.3, 1)  # Красный
            outline_color = (0.8, 0, 0, 1)  # Темно-красный
        else:  # normal
            base_color = (0.478, 0.804, 0.992, 1)  # Голубой
            outline_color = (0.2, 0.4, 0.8, 1)  # Синий

        outline_positions = [
            (-3, -3), (3, -3), (-3, 3), (3, 3),
            (-3, 0), (3, 0), (0, -3), (0, 3),
            (-2, -2), (2, -2), (-2, 2), (2, 2)
        ]

        for dx, dy in outline_positions:
            outline_label = Label(
                text=text,
                font_size=font_size,
                font_name='To Japan',
                color=outline_color,
                pos_hint={'center_x': 0.5, 'center_y': 0.5},
                size_hint=(1, 1),
                halign='center',
                valign='middle'
            )
            outline_label.x += dx
            outline_label.y += dy
            text_container.add_widget(outline_label)


        main_label = Label(
            text=text,
            font_size=font_size,
            font_name='To Japan',
            color=base_color,
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            size_hint=(1, 1),
            halign='center',
            valign='middle'
        )
        text_container.add_widget(main_label)


        anim = Animation(font_size=font_size + 4, duration=0.4) + \
               Animation(font_size=font_size, duration=0.4)
        anim.repeat = True
        anim.start(main_label)

        for child in text_container.children:
            if child != main_label:
                anim_outline = Animation(opacity=0.7, duration=0.4) + \
                               Animation(opacity=1, duration=0.4)
                anim_outline.repeat = True
                anim_outline.start(child)

        return text_container

    def play_current_song_auto(self):
        if self.current_song and self.current_song.get('sound'):
            try:
                if self.sound and self.sound.state == 'play':
                    self.sound.stop()

                self.sound = SoundLoader.load(self.current_song['sound'])
                if self.sound:
                    self.sound.volume = settings_manager.get_game_volume()
                    self.sound.play()
            except Exception as e:
                print(f"Ошибка воспроизведения звука: {e}")

    def update_timer_display(self):
        """Обновить отображение таймера"""
        timer_text = f'⏱ {self.time_left}'

        if hasattr(self, 'timer_label') and self.timer_label:
            self.timer_label.text = timer_text

            if hasattr(self, 'timer_container'):
                for child in self.timer_container.children:
                    if isinstance(child, Label) and child != self.timer_label:
                        if child.text != '⏱':
                            child.text = timer_text

    def start_timer(self):
        """Запустить таймер"""
        self.timer_event = Clock.schedule_interval(self.update_timer, 1)

    def update_timer(self, dt):
        """Обновить таймер"""
        self.time_left -= 1
        self.update_timer_display()

        if self.time_left <= 10:
            if self.timer_label:
                self.timer_label.color = (1, 0.3, 0.3, 1)
        else:
            if self.timer_label:
                self.timer_label.color = (1, 1, 1, 1)

        if self.time_left <= 0:
            if self.timer_event:
                self.timer_event.cancel()

            self.lives -= 1
            self.perfect_completion = False
            self.update_lives_display()

            if self.lives > 0:
                # После таймера определяем новый максимум
                if self.lives == 2:
                    self.max_result = 8
                elif self.lives == 1:
                    self.max_result = 7

                if len(self.completed_songs) >= self.max_result:
                    Clock.schedule_once(lambda dt: self.show_category_completion(), 1.5)
                else:
                    Clock.schedule_once(lambda dt: self.start_new_round(0), 2)
            else:
                Clock.schedule_once(self.game_over, 1.5)

    def game_over(self, dt):
        """Конец игры (3 ошибки)"""
        self.layout.clear_widgets()
        self.layout.add_widget(self.bg)

        # GIF-ка для проигрыша
        game_over_image = Image(
            source='resours/rewards/game_over.gif',
            size_hint=(0.8, 0.5),
            pos_hint={'center_x': 0.5, 'center_y': 0.6},
            anim_delay=0.05
        )
        self.layout.add_widget(game_over_image)

        # Используем create_fancy_text вместо обычного Label
        text_container = self.create_fancy_text(
            text='ИГРА \nОКОНЧЕНА!',
            result_type='gameover',  # Красный цвет
            font_size=36
        )
        text_container.pos_hint = {'center_x': 0.5, 'center_y': 0.3}
        self.layout.add_widget(text_container)

        # КНОПКА "ЕЩЕ РАЗ"
        again_btn = Button(
            text='Еще раз',
            size_hint=(0.4, 0.08),
            pos_hint={'center_x': 0.5, 'y': 0.05},
            background_color=(0.2, 0.6, 0.8, 1),
            color=(1, 1, 1, 1),
            font_name='To Japan',
            font_size=18
        )
        again_btn.bind(on_press=self.restart_game)
        self.layout.add_widget(again_btn)

    def restart_game(self, instance):
        """Начать игру заново"""
        self.layout.clear_widgets()
        self.lives = self.max_lives
        self.completed_songs = []
        self.skipped_songs = []
        self.perfect_completion = True
        self.used_images_in_round = set()
        self.max_result = 9
        self.show_game_ui()
        Clock.schedule_once(self.start_new_round, 0.5)

    def exit_to_category_selection(self, instance):
        """Выйти к выбору категории"""
        if self.sound:
            self.sound.stop()
            self.sound = None

        if self.timer_event:
            self.timer_event.cancel()

        self.selected_mode = None
        self.show_category_selection()

    def go_to_menu(self, instance):
        """Выйти в меню"""
        if self.sound:
            self.sound.stop()
            self.sound = None

        if self.timer_event:
            self.timer_event.cancel()

        self.manager.current = 'menu'


class GuessMelodyApp(App):
    def build(self):
        self.title = "Угадай мелодию 🎵"
        sm = ScreenManager(transition=FadeTransition(duration=0.3))

        # Сначала заставка
        sm.add_widget(SplashScreen(name='splash'))

        # Потом остальные экраны
        sm.add_widget(MenuScreen(name='menu'))
        sm.add_widget(GameScreen(name='game'))
        sm.add_widget(SettingsScreen(name='settings'))
        sm.add_widget(CategoriesScreen(name='categories'))

        # Показываем заставку
        sm.current = 'splash'
        return sm


if __name__ == '__main__':
    GuessMelodyApp().run()