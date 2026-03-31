import tkinter as tk
from tkinter import ttk
import threading
import os
import math

from video_player import VideoPlayer
from audio_player import AudioPlayer


class BlingBangApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Bling-Bang-Bang-Born")
        self.geometry("1100x850")
        self.configure(bg="#111111")
        self.resizable(True, True)

        base_path = os.path.dirname(os.path.abspath(__file__))
        icon_path = os.path.join(base_path, "BlingBangBangBorn.ico")
        if os.path.exists(icon_path):
            self.iconbitmap(icon_path)

        self.video_path = os.path.join(base_path, "assets", "video.mp4")
        self.audio_path = os.path.join(base_path, "assets", "audio.mp3")

        self.video_player = None
        self.audio_player = None
        self.is_preloading = False
        self.is_playing = False
        self.is_paused = False
        self.current_frame_index = 0
        self.total_frames = 0
        self.target_fps = 30.0
        self.frame_interval = 1.0 / self.target_fps

        self.create_ui()
        self.after(100, self.init_players)

    def create_ui(self):
        main_container = tk.Frame(self, bg="#111111")
        main_container.pack(fill="both", expand=True, padx=30, pady=20)

        header = tk.Frame(main_container, bg="#111111")
        header.pack(fill="x", pady=(0, 10))

        tk.Label(
            header, text="BLING BANG BANG BORN",
            bg="#111111", fg="#ffffff", font=("Arial", 18, "bold")
        ).pack(side="left")

        self.status_label = tk.Label(
            header, text="[就绪]",
            bg="#111111", fg="#888888", font=("Consolas", 10)
        )
        self.status_label.pack(side="right")

        display_container = tk.Frame(main_container, bg="#000000")
        display_container.pack(fill="both", expand=True, pady=10)

        self.canvas = tk.Canvas(
            display_container, bg="#000000",
            highlightthickness=0, bd=0, confine=False
        )
        self.canvas.pack(fill="both", expand=True, padx=2, pady=2)

        self.text_id = self.canvas.create_text(
            10, 10, anchor="nw", fill="#ffffff", font=("Consolas", 6)
        )

        progress_container = tk.Frame(main_container, bg="#111111")
        progress_container.pack(fill="x", pady=(15, 5))

        self.progress_label = tk.Label(
            progress_container, text="0:00 / 0:00",
            bg="#111111", fg="#888888", font=("Arial", 10)
        )
        self.progress_label.pack(side="left")

        self.frame_label = tk.Label(
            progress_container, text="第 0 帧",
            bg="#111111", fg="#555555", font=("Arial", 9)
        )
        self.frame_label.pack(side="right")

        progress_bar_container = tk.Frame(main_container, bg="#333333", height=6)
        progress_bar_container.pack(fill="x", pady=(0, 15))
        progress_bar_container.pack_propagate(False)

        self.progress_bar = tk.Canvas(
            progress_bar_container, height=6, bg="#333333",
            highlightthickness=0, bd=0
        )
        self.progress_bar.pack(fill="x", padx=1, pady=1)
        self.progress_rect = self.progress_bar.create_rectangle(
            0, 0, 0, 6, fill="#ffffff", outline=""
        )

        controls = tk.Frame(main_container, bg="#111111")
        controls.pack(fill="x")

        btn_group = tk.Frame(controls, bg="#222222")
        btn_group.pack(side="left")

        self.preload_btn = tk.Button(
            btn_group, text="预加载", command=self.preload_video,
            bg="#333333", fg="#ffffff", font=("Arial", 11, "bold"),
            bd=0, padx=20, pady=10, cursor="hand2",
            activebackground="#555555", activeforeground="#ffffff"
        )
        self.preload_btn.pack(side="left", padx=(5, 0), pady=5)

        self.play_btn = tk.Button(
            btn_group, text="播放", command=self.play,
            bg="#ffffff", fg="#000000", font=("Arial", 11, "bold"),
            bd=0, padx=25, pady=10, cursor="hand2",
            activebackground="#cccccc", activeforeground="#000000"
        )
        self.play_btn.pack(side="left", padx=5, pady=5)

        self.pause_btn = tk.Button(
            btn_group, text="暂停", command=self.pause,
            bg="#333333", fg="#ffffff", font=("Arial", 11, "bold"),
            bd=0, padx=20, pady=10, cursor="hand2",
            activebackground="#555555", activeforeground="#ffffff"
        )
        self.pause_btn.pack(side="left", padx=5, pady=5)

        self.stop_btn = tk.Button(
            btn_group, text="停止", command=self.stop,
            bg="#333333", fg="#ffffff", font=("Arial", 11, "bold"),
            bd=0, padx=20, pady=10, cursor="hand2",
            activebackground="#555555", activeforeground="#ffffff"
        )
        self.stop_btn.pack(side="left", padx=5, pady=5)

        sliders_group = tk.Frame(controls, bg="#111111")
        sliders_group.pack(side="right", fill="x", expand=True, padx=(20, 0))

        volume_row = tk.Frame(sliders_group, bg="#111111")
        volume_row.pack(fill="x", pady=2)

        tk.Label(
            volume_row, text="音量",
            bg="#111111", fg="#888888", font=("Arial", 9)
        ).pack(side="left", padx=(0, 10))

        self.volume_scale = ttk.Scale(
            volume_row, from_=0, to=100, orient="horizontal", command=self.set_volume
        )
        self.volume_scale.set(100)
        self.volume_scale.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.volume_value = tk.Label(
            volume_row, text="100%",
            bg="#111111", fg="#ffffff", font=("Arial", 10, "bold"), width=6
        )
        self.volume_value.pack(side="left")

        fps_row = tk.Frame(sliders_group, bg="#111111")
        fps_row.pack(fill="x", pady=2)

        tk.Label(
            fps_row, text="帧率",
            bg="#111111", fg="#888888", font=("Arial", 9)
        ).pack(side="left", padx=(0, 10))

        self.fps_scale = ttk.Scale(
            fps_row, from_=15, to=60, orient="horizontal", command=self.set_fps
        )
        self.fps_scale.set(30)
        self.fps_scale.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.fps_value = tk.Label(
            fps_row, text="30 FPS",
            bg="#111111", fg="#ffffff", font=("Arial", 10, "bold"), width=8
        )
        self.fps_value.pack(side="left")

        footer = tk.Label(
            main_container,
            text="Python + Tkinter ASCII Video Player",
            bg="#111111", fg="#444444", font=("Arial", 8)
        )
        footer.pack(pady=(10, 0))

    def init_players(self):
        try:
            self.audio_player = AudioPlayer(self.audio_path)
            self.update_status("就绪", "#333333")
        except Exception as e:
            self.update_status("错误", "#ffffff")

    def update_status(self, text, color):
        self.status_label.config(text=f"[{text}]", fg=color)

    def update_progress(self, current_time=0):
        if self.total_frames > 0:
            ratio = current_time / self.video_player.get_duration()
            canvas_width = self.progress_bar.winfo_width()
            if canvas_width > 0:
                self.progress_bar.coords(
                    self.progress_rect, 0, 0, int(canvas_width * ratio), 6
                )

            total_time = f"{int(current_time//60)}:{int(current_time%60):02d}"
            total_full = f"{int(self.video_player.get_duration()//60)}:{int(self.video_player.get_duration()%60):02d}"
            self.progress_label.config(text=f"{total_time} / {total_full}")
            self.frame_label.config(text=f"{total_time}")

    def preload_video(self):
        if self.is_preloading:
            return

        self.is_preloading = True
        self.update_status("加载", "#666666")
        self.preload_btn.config(state="disabled")

        def preload_progress(current, total):
            percent = int(current / total * 100)
            self.after(0, lambda p=percent: self.update_status(f"{p}%", "#666666"))
            self.after(0, lambda c=current, t=total: self.frame_label.config(text=f"已加载 {c}/{t} 帧"))

        def preload_thread():
            try:
                self.video_player = VideoPlayer(self.video_path)
                self.video_player.open()
                self.total_frames = self.video_player.total_frames
                self.video_player.set_progress_callback(preload_progress)
                self.video_player.preload_frames()
                self.total_frames = self.video_player.get_total_frames()
                self.after(0, self.on_preload_complete)
            except Exception as e:
                import traceback
                traceback.print_exc()
                self.after(0, lambda: self.update_status("失败", "#ffffff"))
                self.after(0, lambda: self.preload_btn.config(state="normal"))
                self.is_preloading = False

        threading.Thread(target=preload_thread, daemon=True).start()

    def on_preload_complete(self):
        self.is_preloading = False
        self.preload_btn.config(state="normal")
        self.update_status("完成", "#333333")
        self.update_progress(0)

    def play(self):
        if not self.video_player or self.is_preloading:
            self.update_status("请加载", "#666666")
            return

        if self.is_paused:
            self.is_paused = False
            if self.audio_player:
                self.audio_player.unpause()
            self.update_status("播放", "#ffffff")
            self.play_loop()
            return

        self.is_playing = True
        self.video_player.reset()

        if self.audio_player:
            self.audio_player.stop()
            self.audio_player.play()

        self.update_status("播放", "#ffffff")
        self.play_loop()

    def play_loop(self):
        if not self.is_playing or self.is_paused:
            return

        if self.audio_player:
            current_time = self.audio_player.get_current_time()
        else:
            current_time = 0

        if current_time >= self.video_player.get_duration():
            self.stop()
            return

        ascii_frame = self.video_player.get_frame_at_time(current_time)
        if ascii_frame:
            self.canvas.itemconfig(self.text_id, text=ascii_frame)
            self.update_progress(current_time)

        self.after(16, self.play_loop)

    def pause(self):
        if not self.is_playing:
            return

        self.is_paused = not self.is_paused

        if self.is_paused:
            if self.audio_player:
                self.audio_player.pause()
            self.update_status("暂停", "#666666")
        else:
            if self.audio_player:
                self.audio_player.unpause()
            self.update_status("播放", "#ffffff")
            self.play_loop()

    def stop(self):
        self.is_playing = False
        self.is_paused = False

        if self.audio_player:
            self.audio_player.stop()

        self.canvas.itemconfig(self.text_id, text="")
        self.progress_label.config(text="0:00 / 0:00")
        self.frame_label.config(text="0:00")
        self.progress_bar.coords(self.progress_rect, 0, 0, 0, 6)
        self.update_status("停止", "#444444")

    def set_volume(self, value):
        if not hasattr(self, 'volume_value'):
            return
        vol = int(float(value))
        self.volume_value.config(text=f"{vol}%")
        if self.audio_player:
            self.audio_player.set_volume(vol / 100.0)

    def set_fps(self, value):
        if not hasattr(self, 'fps_value'):
            return
        fps = int(float(value))
        self.target_fps = fps
        self.frame_interval = 1.0 / fps
        self.fps_value.config(text=f"{fps} FPS")

    def destroy(self):
        if self.audio_player:
            self.audio_player.stop()
        if self.video_player:
            self.video_player.release()
        super().destroy()


def main():
    app = BlingBangApp()
    app.mainloop()


if __name__ == "__main__":
    main()
