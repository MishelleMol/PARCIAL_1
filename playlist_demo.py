from playlist import Playlist


def build_song_data():
    songs = [
        {"name": "Yellow", "artist": "Coldplay", "album": "Parachutes"},
        {"name": "Fix You", "artist": "Coldplay", "album": "X&Y"},
        {"name": "Viva La Vida", "artist": "Coldplay", "album": "Viva La Vida"},
        {"name": "Paradise", "artist": "Coldplay", "album": "Mylo Xyloto"},
        {"name": "The Scientist", "artist": "Coldplay", "album": "A Rush of Blood to the Head"},
        {"name": "Clocks", "artist": "Coldplay", "album": "A Rush of Blood to the Head"},
        {"name": "Adventure of a Lifetime", "artist": "Coldplay", "album": "A Head Full of Dreams"},
        {"name": "Hymn for the Weekend", "artist": "Coldplay", "album": "A Head Full of Dreams"},
        {"name": "Sky Full of Stars", "artist": "Coldplay", "album": "Ghost Stories"},
        {"name": "Shiver", "artist": "Coldplay", "album": "Parachutes"},

        {"name": "Style", "artist": "Taylor Swift", "album": "1989"},
        {"name": "Blank Space", "artist": "Taylor Swift", "album": "1989"},
        {"name": "Lover", "artist": "Taylor Swift", "album": "Lover"},
        {"name": "Cruel Summer", "artist": "Taylor Swift", "album": "Lover"},
        {"name": "Cardigan", "artist": "Taylor Swift", "album": "Folklore"},
        {"name": "Willow", "artist": "Taylor Swift", "album": "Evermore"},
        {"name": "Love Story", "artist": "Taylor Swift", "album": "Fearless"},
        {"name": "You Belong With Me", "artist": "Taylor Swift", "album": "Fearless"},
        {"name": "Lavender Haze", "artist": "Taylor Swift", "album": "Midnights"},
        {"name": "Anti-Hero", "artist": "Taylor Swift", "album": "Midnights"},

        {"name": "Levitating", "artist": "Dua Lipa", "album": "Future Nostalgia"},
        {"name": "Don't Start Now", "artist": "Dua Lipa", "album": "Future Nostalgia"},
        {"name": "Physical", "artist": "Dua Lipa", "album": "Future Nostalgia"},
        {"name": "New Rules", "artist": "Dua Lipa", "album": "Dua Lipa"},
        {"name": "Break My Heart", "artist": "Dua Lipa", "album": "Future Nostalgia"},
        {"name": "Hallucinate", "artist": "Dua Lipa", "album": "Future Nostalgia"},
        {"name": "Be the One", "artist": "Dua Lipa", "album": "Dua Lipa"},
        {"name": "IDGAF", "artist": "Dua Lipa", "album": "Dua Lipa"},
        {"name": "Pretty Please", "artist": "Dua Lipa", "album": "Future Nostalgia"},
        {"name": "We're Good", "artist": "Dua Lipa", "album": "Future Nostalgia"},

        {"name": "As It Was", "artist": "Harry Styles", "album": "Harry's House"},
        {"name": "Watermelon Sugar", "artist": "Harry Styles", "album": "Fine Line"},
        {"name": "Adore You", "artist": "Harry Styles", "album": "Fine Line"},
        {"name": "Golden", "artist": "Harry Styles", "album": "Fine Line"},
        {"name": "Lights Up", "artist": "Harry Styles", "album": "Fine Line"},
        {"name": "Late Night Talking", "artist": "Harry Styles", "album": "Harry's House"},
        {"name": "Satellite", "artist": "Harry Styles", "album": "Harry's House"},
        {"name": "Kiwi", "artist": "Harry Styles", "album": "Harry Styles"},
        {"name": "Sign of the Times", "artist": "Harry Styles", "album": "Harry Styles"},
        {"name": "Daylight", "artist": "Harry Styles", "album": "Harry's House"},

        {"name": "Blinding Lights", "artist": "The Weeknd", "album": "After Hours"},
        {"name": "Save Your Tears", "artist": "The Weeknd", "album": "After Hours"},
        {"name": "Starboy", "artist": "The Weeknd", "album": "Starboy"},
        {"name": "Can't Feel My Face", "artist": "The Weeknd", "album": "Beauty Behind the Madness"},
        {"name": "The Hills", "artist": "The Weeknd", "album": "Beauty Behind the Madness"},
        {"name": "Earned It", "artist": "The Weeknd", "album": "Beauty Behind the Madness"},
        {"name": "Die For You", "artist": "The Weeknd", "album": "Starboy"},
        {"name": "Often", "artist": "The Weeknd", "album": "Beauty Behind the Madness"},
        {"name": "Out of Time", "artist": "The Weeknd", "album": "Dawn FM"},
        {"name": "Sacrifice", "artist": "The Weeknd", "album": "Dawn FM"},

        {"name": "Bad Romance", "artist": "Lady Gaga", "album": "The Fame Monster"},
        {"name": "Poker Face", "artist": "Lady Gaga", "album": "The Fame"},
        {"name": "Just Dance", "artist": "Lady Gaga", "album": "The Fame"},
        {"name": "Shallow", "artist": "Lady Gaga", "album": "A Star Is Born"},
        {"name": "Rain on Me", "artist": "Lady Gaga", "album": "Chromatica"},
        {"name": "Alejandro", "artist": "Lady Gaga", "album": "The Fame Monster"},
        {"name": "Born This Way", "artist": "Lady Gaga", "album": "Born This Way"},
        {"name": "Telephone", "artist": "Lady Gaga", "album": "The Fame Monster"},
        {"name": "Applause", "artist": "Lady Gaga", "album": "Artpop"},
        {"name": "Paparazzi", "artist": "Lady Gaga", "album": "The Fame"},

        {"name": "Peaches", "artist": "Justin Bieber", "album": "Justice"},
        {"name": "Sorry", "artist": "Justin Bieber", "album": "Purpose"},
        {"name": "Love Yourself", "artist": "Justin Bieber", "album": "Purpose"},
        {"name": "Ghost", "artist": "Justin Bieber", "album": "Justice"},
        {"name": "Stay", "artist": "Justin Bieber", "album": "Stay"},
        {"name": "Baby", "artist": "Justin Bieber", "album": "My World 2.0"},
        {"name": "Yummy", "artist": "Justin Bieber", "album": "Changes"},
        {"name": "Intentions", "artist": "Justin Bieber", "album": "Changes"},
        {"name": "What Do You Mean?", "artist": "Justin Bieber", "album": "Purpose"},
        {"name": "Boyfriend", "artist": "Justin Bieber", "album": "Believe"},

        {"name": "Rolling in the Deep", "artist": "Adele", "album": "21"},
        {"name": "Hello", "artist": "Adele", "album": "25"},
        {"name": "Someone Like You", "artist": "Adele", "album": "21"},
        {"name": "Easy On Me", "artist": "Adele", "album": "30"},
        {"name": "Set Fire to the Rain", "artist": "Adele", "album": "21"},
        {"name": "Skyfall", "artist": "Adele", "album": "Skyfall"},
        {"name": "Send My Love", "artist": "Adele", "album": "25"},
        {"name": "Oh My God", "artist": "Adele", "album": "30"},
        {"name": "Rumour Has It", "artist": "Adele", "album": "21"},
        {"name": "When We Were Young", "artist": "Adele", "album": "25"},

        {"name": "Uptown Funk", "artist": "Bruno Mars", "album": "Uptown Special"},
        {"name": "24K Magic", "artist": "Bruno Mars", "album": "24K Magic"},
        {"name": "Locked Out of Heaven", "artist": "Bruno Mars", "album": "Unorthodox Jukebox"},
        {"name": "Just the Way You Are", "artist": "Bruno Mars", "album": "Doo-Wops & Hooligans"},
        {"name": "Grenade", "artist": "Bruno Mars", "album": "Doo-Wops & Hooligans"},
        {"name": "That's What I Like", "artist": "Bruno Mars", "album": "24K Magic"},
        {"name": "Treasure", "artist": "Bruno Mars", "album": "Unorthodox Jukebox"},
        {"name": "Count on Me", "artist": "Bruno Mars", "album": "Doo-Wops & Hooligans"},
        {"name": "Versace on the Floor", "artist": "Bruno Mars", "album": "24K Magic"},
        {"name": "Talking to the Moon", "artist": "Bruno Mars", "album": "Doo-Wops & Hooligans"},

        {"name": "Firework", "artist": "Katy Perry", "album": "Teenage Dream"},
        {"name": "Roar", "artist": "Katy Perry", "album": "Prism"},
        {"name": "Dark Horse", "artist": "Katy Perry", "album": "Prism"},
        {"name": "California Gurls", "artist": "Katy Perry", "album": "Teenage Dream"},
        {"name": "Teenage Dream", "artist": "Katy Perry", "album": "Teenage Dream"},
        {"name": "Hot N Cold", "artist": "Katy Perry", "album": "One of the Boys"},
        {"name": "Last Friday Night", "artist": "Katy Perry", "album": "Teenage Dream"},
        {"name": "Part of Me", "artist": "Katy Perry", "album": "Teenage Dream"},
        {"name": "Wide Awake", "artist": "Katy Perry", "album": "Teenage Dream"},
        {"name": "E.T.", "artist": "Katy Perry", "album": "Teenage Dream"},
    ]
    return songs


def load_playlist(playlist: Playlist, songs_data: list):
    for song in songs_data:
        playlist.add_song(song)


def show_menu():
    print()
    print("1. Play current song")
    print("2. Next song")
    print("3. Previous song")
    print("4. Show total songs")
    print("5. Enable shuffle")
    print("6. Disable shuffle")
    print("7. Exit")
    print()


def main():
    playlist = Playlist()

    songs_data = build_song_data()
    load_playlist(playlist, songs_data)

    print("Playlist loaded successfully")
    print(f"Total songs loaded: {len(playlist)}")

    while True:
        show_menu()
        option = input("Choose an option: ")

        if option == "1":
            playlist.play()
        elif option == "2":
            playlist.next()
        elif option == "3":
            playlist.previous()
        elif option == "4":
            print(f"Total songs: {len(playlist)}")
        elif option == "5":
            playlist.enable_shuffle()
        elif option == "6":
            playlist.disable_shuffle()
        elif option == "7":
            print("Goodbye")
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()