import cv2
import threading
import time
import os
from ascii_renderer import frame_to_ascii


class VideoPlayer:
    def __init__(self, video_path):
        self.video_path = video_path
        self.capture = None
        self.total_frames = 0
        self.current_frame = 0
        self.fps = 30.0
        self.is_playing = False
        self.is_paused = False
        self.ascii_list = []
        self.progress_callback = None
        self.video_duration = 0

    def open(self):
        video_path_bytes = self.video_path.encode('utf-8')
        self.capture = cv2.VideoCapture(video_path_bytes.decode('utf-8'))
        if not self.capture.isOpened():
            raise Exception(f"无法打开视频文件: {self.video_path}")

        self.total_frames = int(self.capture.get(cv2.CAP_PROP_FRAME_COUNT))
        self.fps = self.capture.get(cv2.CAP_PROP_FPS)

        if self.fps <= 0:
            self.fps = 30.0

        self.video_duration = self.total_frames / self.fps
        self.current_frame = 0
        return self.total_frames

    def set_progress_callback(self, callback):
        self.progress_callback = callback

    def preload_frames(self, start_frame=0, count=None):
        if count is None:
            count = self.total_frames

        try:
            self.capture.set(cv2.CAP_PROP_POS_FRAMES, start_frame)
        except:
            pass

        frame_count = 0
        batch_size = 100

        while frame_count < count and frame_count < self.total_frames:
            try:
                ret, frame = self.capture.read()
            except:
                break

            if not ret:
                break

            try:
                ascii_frame = frame_to_ascii(frame)
                self.ascii_list.append(ascii_frame)
            except:
                self.ascii_list.append("")

            frame_count += 1

            if self.progress_callback and frame_count % 100 == 0:
                try:
                    self.progress_callback(frame_count, count)
                except:
                    pass

        try:
            self.capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
        except:
            pass
        self.current_frame = 0

    def get_frame_at_time(self, time_seconds):
        frame_index = int(time_seconds * self.fps)
        frame_index = max(0, min(frame_index, len(self.ascii_list) - 1))
        if frame_index >= len(self.ascii_list):
            return ""
        return self.ascii_list[frame_index]

    def read_frame(self):
        if self.current_frame >= len(self.ascii_list):
            return None
        ascii_frame = self.ascii_list[self.current_frame]
        self.current_frame += 1
        return ascii_frame

    def get_frame_at(self, index):
        if index >= len(self.ascii_list):
            return None
        return self.ascii_list[index]

    def reset(self):
        self.current_frame = 0

    def release(self):
        if self.capture:
            try:
                self.capture.release()
            except:
                pass
            self.capture = None

    def get_total_frames(self):
        return len(self.ascii_list)

    def get_current_frame(self):
        return self.current_frame

    def get_fps(self):
        return self.fps

    def get_duration(self):
        return self.video_duration
