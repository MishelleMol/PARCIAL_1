from playlist import Playlist
import time
from memory_profiler import profile


def build_song_data():
    songs = []
    
    for i in range(100):
        song = {
            "name": f"Song {i}",
            "artist": f"Artist {i}",
            "album": f"Album {i}"
        }
        songs.append(song)

    return songs


@profile
def load_playlist_profile():
    playlist = Playlist()
    songs_data = build_song_data()

    start_time = time.time()

    for song in songs_data:
        playlist.add_song(song)

    end_time = time.time()

    print()
    print("Total songs loaded:", len(playlist))
    print("Execution time:", end_time - start_time)


if __name__ == "__main__":
    load_playlist_profile()