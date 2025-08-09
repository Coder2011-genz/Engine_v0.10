import sounddevice as sd
import numpy as np
import wave
import time

class Audio:
    def __init__(self):
        self.sound_objects = {}

    def load_sound(self, file_path):
        """Tải tệp âm thanh từ đường dẫn và lưu trữ dưới dạng numpy array"""
        try:
            with wave.open(file_path, 'rb') as wav_file:
                framerate = wav_file.getframerate()
                n_frames = wav_file.getnframes()
                sound_data = wav_file.readframes(n_frames)
                sound_array = np.frombuffer(sound_data, dtype=np.int16)
                return sound_array, framerate
        except Exception as e:
            print(f"Error loading sound: {e}")
            return None, None

    def play(self, sound_array, framerate):
        """Phát âm thanh"""
        sd.play(sound_array, framerate)
        sd.wait()

    def stop(self):
        """Dừng phát âm thanh"""
        sd.stop()
    
    def adjust_volume(self, sound_array, volume_factor):
        """Điều chỉnh âm lượng của âm thanh"""
        return np.int16(sound_array * volume_factor)

    def fade_out(self, sound_array, fade_duration, framerate):
        """Hiệu ứng fade out âm thanh"""
        fade_steps = int(fade_duration * framerate)
        for i in range(fade_steps):
            volume_factor = 1 - (i / fade_steps)
            faded_sound = self.adjust_volume(sound_array, volume_factor)
            sd.play(faded_sound, framerate)
            time.sleep(1 / framerate)
        sd.stop()

# # Yêu cầu người dùng nhập đường dẫn tệp âm thanh
# file_path = "assets/gun_sound.wav"

# # Tạo đối tượng Audio
# audio = Audio()

# # Tải âm thanh từ tệp
# sound_array, framerate = audio.load_sound(file_path)

# if sound_array is not None:
#     # Phát âm thanh
#     print("Đang phát âm thanh...")
#     audio.play(sound_array, framerate)
    
#     # Dừng âm thanh sau 5 giây (hoặc bạn có thể thay đổi thời gian tùy ý)
#     time.sleep(5)
#     audio.stop()

#     # Thực hiện fade out (hoặc bạn có thể bỏ qua phần này nếu không cần)
#     print("Thực hiện fade out...")
#     audio.fade_out(sound_array, fade_duration=3, framerate=framerate)
# else:
#     print("Không thể tải âm thanh từ tệp!")
