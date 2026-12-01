"""Задание 2: класс Playlist с __len__, __getitem__, __contains__, __iter__ —
чтобы работали len(), p[0], in и for.
"""
class Playlist:
    def __init__(self, tracks):
        self.tracks = list(tracks)

    def __len__(self):
        return len(self.tracks)

    def __getitem__(self, index):
        return self.tracks[index]

    def __contains__(self, track):
        return track in self.tracks

    def __iter__(self):
        return iter(self.tracks)


if __name__ == "__main__":
    p = Playlist(["Кино — Пачка сигарет", "Сплин — Выхода нет", "Би-2 — Полковник"])

    print("Треков:", len(p))
    print("Первый:", p[0])
    print("Есть ли Сплин:", "Сплин — Выхода нет" in p)
    for track in p:
        print("—", track)
