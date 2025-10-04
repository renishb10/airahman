import music21
import numpy as np
import io
from scipy.io.wavfile import write as write_wav
from synthesizer import Synthesizer, Waveform

def note_to_frequency(notes):
    freqs = []

    for note in notes:
        try:
            n = music21.note.Note(note)
            freqs.append(n.pitch.frequency)
        except:
            continue
    
    return freqs

def generate_wavebytes(frequencies, duration=0.5, sample_rate=44100):
    synthesizer = Synthesizer(osc1_waveform=Waveform.sine, osc1_volume=0.7,
                              use_osc2=False)
    
    audio = np.concatenate([synthesizer.generate_constant_wave(freq, duration) for freq in frequencies])

    buffer = io.BytesIO()
    write_wav(buffer, sample_rate, audio.astype(np.float32))

    return buffer.getvalue()