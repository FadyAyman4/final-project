import tkinter as tk
from tkinter import filedialog
import sounddevice as sd
import wave
import os
import numpy as np


class AudioFeature:
    def __init__(self, root):
        self.root = root
        self.root.title("Audio Feature")
        self.root.configure(bg='#D2B48C')

        self.audio_directory = "audio_comments/"
        if not os.path.exists(self.audio_directory):
            os.makedirs(self.audio_directory)

        self.comment_box = tk.Listbox(self.root, width=50, bg='#F5F5DC')
        self.comment_box.pack(pady=10)

        self.input_comment = tk.Entry(self.root, width=50, bg='#F5F5DC')
        self.input_comment.pack(pady=10)

        self.btn_add_comment = tk.Button(self.root, text="Add Comment", command=self.add_comment, bg='#7B3F00',
            fg='#F5F5DC', font=("Arial", 12, "bold"))
        self.btn_add_comment.pack(pady=10)

        self.input_duration = tk.Entry(self.root, width=5, bg='#F5F5DC')
        self.input_duration.pack(pady=10)
        self.input_duration.insert(0, "10")

        button_frame = tk.Frame(self.root, bg='#D2B48C')
        button_frame.pack(pady=10)

        self.btn_play = tk.Button(button_frame, text="Play Audio for Selected Comment", command=self.play_voice,
                                bg='#7B3F00', fg='#F5F5DC', font=("Arial", 12, "bold"))
        self.btn_play.pack(side=tk.LEFT, padx=10)

        self.btn_record = tk.Button(button_frame, text="Record Audio for Selected Comment", command=self.record_voice,
                                    bg='#7B3F00', fg='#F5F5DC', font=("Arial", 12, "bold"))
        self.btn_record.pack(side=tk.RIGHT, padx=10)
        self.comments_audio = {}

    def add_comment(self):
        new_comment = self.input_comment.get()
        if new_comment:
            self.comment_box.insert(tk.END, new_comment)
            self.comments_audio[new_comment] = None
            self.input_comment.delete(0, tk.END)

    def show_custom_message(self, title, message):
        custom_message_window = tk.Toplevel(self.root)
        custom_message_window.title(title)
        custom_message_window.configure(bg='#F5F5DC')
        label = tk.Label(custom_message_window, text=message, bg='#F5F5DC', fg='#000000', font=("Arial", 12, "bold"))
        label.pack(padx=20, pady=20)

        ok_button = tk.Button(custom_message_window, text="OK", command=custom_message_window.destroy, bg='#7B3F00',
            fg='#F5F5DC', font=("Arial", 12, "bold"))
        ok_button.pack(pady=10)

    def record_voice(self):
        selected_comment = self.comment_box.curselection()
        if not selected_comment:
            self.show_custom_message("Warning", "Please select a comment to record audio for.")
            return

        try:
            record_duration = int(self.input_duration.get())
        except ValueError:
            self.show_custom_message("Error", "Please enter a valid duration in seconds.")
            return

        sample_rate = 2000
        comment_index = selected_comment[0]
        comment_text = self.comment_box.get(comment_index)

        self.show_custom_message("Info", f"Recording audio for comment: '{comment_text}'")
        audio_recording = sd.rec(int(record_duration * sample_rate), samplerate=sample_rate, channels=1)
        sd.wait()

        file_path = filedialog.asksaveasfilename(defaultextension=".wav", filetypes=[("WAV files", "*.wav")],
            initialdir=self.audio_directory, title="Save Audio")
        if file_path:
            with wave.open(file_path, 'wb') as wave_file:
                wave_file.setframerate(sample_rate)
                wave_file.writeframes(audio_recording.tobytes())
            self.comments_audio[comment_text] = file_path
            self.show_custom_message("Your audio has been successfully recorded and saved!")

    def play_voice(self):
        selected_comment = self.comment_box.curselection()
        if not selected_comment:
            self.show_custom_message("Warning", "Please select a comment to play audio for.")
            return

        comment_text = self.comment_box.get(selected_comment)
        audio_path = self.comments_audio.get(comment_text)

        if audio_path:
            with wave.open(audio_path, 'rb') as wave_file:
                sample_rate = wave_file.getframerate()
                frames = wave_file.readframes(wave_file.getnframes())
                frames = np.frombuffer(frames, dtype=np.int16)
                sd.play(frames, samplerate=sample_rate)
                sd.wait()
        else:
            self.show_custom_message("Warning", "No audio associated with this comment.")


if __name__ == "__main__":
    root_window = tk.Tk()
    root_window.configure(bg='#D2B48C')
    voice_system = AudioFeature(root_window)
    root_window.mainloop()