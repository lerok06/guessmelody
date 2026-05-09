import kivy
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.text import LabelBase  # ← это должно быть!
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.slider import Slider
import random
import os
import json
from kivy.core.audio import SoundLoader