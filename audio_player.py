import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import pygame
import time


class AudioPlayer:
    def __init__(self, audio_path=None):
        pygame.init()
        pygame.mixer.pre_init(44100, -16, 2, 2048)
        pygame.mixer.init()
        self.current_path = None
        self.is_playing = False
        self.is_paused = False
        self.volume = 1.0
        self.start_time = 0
        self.pause_offset = 0
        if audio_path:
            self.load(audio_path)

    def load(self, audio_path):
        self.current_path = audio_path
        pygame.mixer.music.load(audio_path)

    def play(self, loops=0):
        if self.current_path:
            pygame.mixer.music.play(loops)
            self.is_playing = True
            self.is_paused = False
            self.start_time = time.time()
            self.pause_offset = 0

    def pause(self):
        if self.is_playing and not self.is_paused:
            pygame.mixer.music.pause()
            self.is_paused = True
            if self.start_time > 0:
                self.pause_offset += time.time() - self.start_time

    def unpause(self):
        if self.is_playing and self.is_paused:
            pygame.mixer.music.unpause()
            self.is_paused = False
            self.start_time = time.time()

    def stop(self):
        pygame.mixer.music.stop()
        self.is_playing = False
        self.is_paused = False
        self.start_time = 0
        self.pause_offset = 0

    def set_volume(self, volume):
        self.volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self.volume)

    def get_volume(self):
        return self.volume

    def is_busy(self):
        return pygame.mixer.music.get_busy()

    def get_current_time(self):
        if not self.is_playing:
            return 0
        if self.is_paused:
            return self.pause_offset
        return self.pause_offset + (time.time() - self.start_time)

    def __del__(self):
        try:
            pygame.mixer.music.stop()
            pygame.quit()
        except:
            pass
