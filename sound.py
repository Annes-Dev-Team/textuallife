import time
import pygame.mixer as pm

def play_sound(sound:pm.Sound):
    sound.play()
    while pm.get_busy():
        time.sleep(0.1)
