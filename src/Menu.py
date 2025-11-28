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
        args = parts[1:]

        if command == "adds":
            art.adds_artist(*args)

        elif command == "dels":
            art.dels_artist(*args)

        elif command == "finds":
            result = art.finds_artist(*args)
            if result is not None:
                print(result.to_string())

        elif command == "prints":
            art.prints_artists(*args)

        elif command == "cls":
            art.cls_information(*args)

        elif command == "findms":
            music = sf.findms_song(*args)
            print(music.to_string())

        elif command == "addms":
            sf.addms_song(*args)

        # elif command == "delms":
        #     sf.()

        elif command == "searchw":
            position = sf.searchw()
            if position is not None:
                print(position)

        elif command == "countw":
            count = sf.countw()
            if count is not None:
                print(f"count : {count}")

        elif command == "addp":
            pl.addp_playlist()

        elif command == "addms":
            pl.addmp_music()

        elif command == "searchp":
            playlist = pl.searchp_playlist()
            if playlist is not None:
                print(playlist.to_string())

        elif command == "searchmp":
            music = pl.searchmp_music()
            if music is not None:
                print(music.to_string())

        elif command == "delmp":
            pl.delmp_music()

        elif command == "showp":
            pl.showp()

        elif command == "playm":
            bh.playm()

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
