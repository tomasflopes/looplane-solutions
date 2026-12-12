notes = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
note_index = {note: index for index, note in enumerate(notes)}
note_index.update({"Db": 1, "Eb": 3, "Gb": 6, "Ab": 8, "Bb": 10})

with open(0, "r") as f:
    data = f.read().split()

semitones = int(data[0]) % len(notes)
melody = data[1:]

print(*(notes[(note_index[note] + semitones) % len(notes)] for note in melody))
