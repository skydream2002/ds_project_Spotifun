import Artist_Repo as art
import songs_functions as sf
import Playlist_Repo as pl
import Broadcast_history as bh
import rating

def main_menu():
    while True:
        cmd = input("---->>>> ").strip()
        parts = cmd.split()

        if len(parts) == 0:
            continue

        command = parts[0]

        if command == "addms":
            music_name = parts[1]

            artist_name = input().strip()
            year = int(input().strip())
            rating = int(input().strip())

            lyrics_text = ""
            while True:
                line = input().rstrip("\n")
                if line == "$end":
                    break
                lyrics_text += line + " " 

            sf.addms_song(music_name, artist_name, year, rating, lyrics_text)
            continue
        args = parts[1:]

        if command == "adds":
            art.adds_artist(*args)

        elif command == "dels":
            art.dels_artist(*args)

        elif command == "finds":
            result = art.finds_artist(*args)
            if result is not None:
                print(result.to_string())
            else:
                print("artist not exists")

        elif command == "prints":
            art.prints_artists(*args)

        elif command == "cls":
            art.cls_information(*args)

        elif command == "findms":
            music = sf.findms_song(*args)
            if music is not None:
                print(music.to_string())
            else :
                print("music not found.")

        # elif command == "delms":
        #     sf.()

        elif command == "searchw":
            position = sf.searchw(*args)
            if position is not None:
                print(position)

        elif command == "countw":
            count = sf.countw(*args)
            if count is not None:
                print(f"count : {count}")

        elif command == "addp":
            pl.addp_playlist(*args)

        elif command == "addms":
            pl.addmp_music(*args)

        elif command == "searchp":
            playlist = pl.searchp_playlist(*args)
            if playlist is not None:
                print(playlist.to_string())

        elif command == "searchmp":
            music = pl.searchmp_music(*args)
            if music is not None:
                print(music.to_string())

        elif command == "delmp":
            pl.delmp_music(*args)

        elif command == "showp":
            pl.showp(*args)

        elif command == "playm":
            bh.playm(*args)

        elif command == "undo_playm":
            bh.undo_playm()

        elif command == "get_max_rated":
            rating.get_max_rated()

        elif command == "get_min_rated":
            rating.get_min_rated()

        elif command in ("exit", "quit"):
            print("Bye!")
            break

        else:
            print("Unknown command")


if __name__ == "__main__":
    main_menu()
