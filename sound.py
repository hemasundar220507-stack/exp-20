import soundfile as sf
import matplotlib.pyplot as plt
import numpy as np
from pydub import AudioSegment

audio, sample_rate = sf.read(r"C:\\Users\\HEMA SUNDARA RAO\\Downloads\\Monica.mp3")

sf.write(r"C:\\Users\\HEMA SUNDARA RAO\\Downloads\\Monica.mp3", audio, sample_rate)

audio_pydub = AudioSegment.from_file(r"C:\\Users\\HEMA SUNDARA RAO\\Downloads\\Monica.mp3")

audio_fade_in = audio_pydub.fade_in(2000) 

samples = np.array(audio_fade_in.get_array_of_samples())
time = np.linspace(0, len(audio_fade_in) / 1000, num=len(samples)) 

plt.figure(figsize=(12, 4))
plt.plot(time, samples)
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.title('Audio Signal with Fade In')
plt.grid(True)
plt.show()