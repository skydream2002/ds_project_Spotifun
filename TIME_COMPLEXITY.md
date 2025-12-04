# Time Complexity Analysis

## Data Structures

### HashMap (Hash Table with Chaining)
- **Insert**: O(1) average, O(n) worst case (all keys hash to same bucket)
- **Get**: O(1) average, O(n) worst case
- **Delete**: O(1) average, O(n) worst case
- **Size**: O(1)

### SparseSet (Dense/Sparse Array)
- **Insert**: O(1)
- **Get**: O(1)
- **Delete**: O(1) - swap with last, update pointers
- Supports O(1) deletion by moving last element to deleted position

### Stack
- **Push**: O(1)
- **Pop**: O(1)
- **Is Empty**: O(1)

### MinHeap / MaxHeap
- **Insert**: O(log n) - bubble up
- **Get Min/Max**: O(1) - access root
- **Remove**: Not implemented efficiently; filtering data array is O(n)

---

## Artist_Repo Functions

### `adds_artist(id, name)`
**Time Complexity**: **O(L)** where L = length of artist name
- SparseSet insert: O(1)
- HashMap insert: O(L) - hashing the string name
- Prints output: O(1)

### `dels_artist(id)`
**Time Complexity**: **O(L)** where L = length of artist name
- SparseSet get: O(1)
- Get artist object: O(1)
- HashMap delete: O(L) - hashing the string name for deletion
- SparseSet swap and update: O(1)
- **Note**: With lazy-deletion approach (not iterating songs), this is O(L) not O(k) where k = number of songs

### `finds_artist(id)`
**Time Complexity**: **O(1)**
- SparseSet lookup: O(1)
- Return artist object: O(1)

### `prints_artists()`
**Time Complexity**: **O(a)** where a = number of artists
- Iterates all artists: O(a)
- Each print: O(1)

### `cls_information()`
**Time Complexity**: **O(1)** (bounded by constant 100)
- Loops 100 times (constant): O(100) = O(1)
- Setting array indices: O(1) each

---

## Songs_Functions

### `addms_song(name, artist_name, year, rating, content)`
**Time Complexity**: **O(L1 + L2 + C)** where L1 = song name length, L2 = artist name length, C = content length
- HashMap size(): O(1)
- Create Song object: O(C) - storing content
- Insert into `all_songs_by_id`: O(1)
- Insert into `all_songs_by_name`: O(L1) - hashing song name
- Add rating (insert to heaps): O(log n) - where n = total songs
- Get artist from map: O(L2) - hashing artist name
- Add song to artist: O(1)

### `findms_song(music_name)`
**Time Complexity**: **O(L + A)** where L = song name length, A = artist name length
- Get from `all_songs_by_name`: O(L) - hashing
- Get artist from `artists_map`: O(A) - hashing
- Lazy-deletion check: O(1)
- With lazy deletion: songs of deleted artists are not returned without iterating

### `delms(artist_id, music_id)`
**Time Complexity**: **O(P + H + R)** where P = playlists capacity, H = history size, R = total songs in rating heaps
- Find artist: O(1)
- Get song from artist: O(1)
- Delete from artist's song map: O(1)
- Delete from `all_songs_by_id`: O(1)
- Delete from `all_songs_by_name`: O(L) - string length
- **Iterate all playlists**: O(P) - must scan all buckets in HashMap
- **Delete from each playlist**: O(1) per song removal
- **Rebuild history stack**: O(H) - pop all, push back filtered songs
- **Rebuild rating heaps**: O(R) - filter both heap data arrays
- **Overall**: O(P + H + R + L)

### `searchw(artist_id, music_id, word)`
**Time Complexity**: **O(1 + C)** where C = song content length
- Find artist: O(1)
- Get song: O(1)
- Get content: O(1)
- String find (`.find()`): O(C) - scans entire content for first occurrence
- Build position range: O(1)

### `countw(artist_id, music_id, word)`
**Time Complexity**: **O(C * W)** where C = song content length, W = word length
- Find artist: O(1)
- Get song: O(1)
- Get content and lowercase: O(C)
- Loop: O(C) - iterate through content
- Each `.find(word, start)`: O(C * W) worst case using simple string matching
- **Overall**: O(C * W) for word counting

---

## Playlist_Repo Functions

### `addp_playlist(playlist_id, playlist_name)`
**Time Complexity**: **O(1)**
- Create Playlist: O(1)
- HashMap insert: O(1)

### `addmp_music(music_id, playlist_id)`
**Time Complexity**: **O(1)**
- Get playlist: O(1)
- Get song from global map: O(1)
- Add song to playlist: O(1)

### `searchp_playlist(playlist_id)`
**Time Complexity**: **O(1)**
- HashMap get: O(1)

### `searchmp_music(playlist_id, music_id)`
**Time Complexity**: **O(1)**
- Get playlist: O(1)
- Get songs map: O(1)
- Get music from map: O(1)

### `delmp_music(playlist_id, music_id)`
**Time Complexity**: **O(1)**
- Get playlist: O(1)
- Insert None (mark as deleted): O(1)

### `showp(playlist_id)`
**Time Complexity**: **O(S log S)** where S = number of songs in playlist
- Get playlist: O(1)
- Iterate all buckets in songs map: O(capacity) = O(S) on average
- Collect songs into list: O(S)
- Sort songs by year: O(S log S) - merge/quicksort
- Print songs: O(S)
- **Overall**: O(S log S)

---

## Broadcast_History Functions

### `playm(artist_id, music_id)`
**Time Complexity**: **O(1)**
- Find artist: O(1)
- Get song: O(1)
- Stack push: O(1)

### `undo_playm()`
**Time Complexity**: **O(1)**
- Stack pop: O(1)

---

## Rating Functions

### `add_rating(song)`
**Time Complexity**: **O(log n)** where n = total songs
- Create RatingNode: O(1)
- MinHeap insert with bubble-up: O(log n)
- MaxHeap insert with bubble-up: O(log n)

### `get_max_rated()`
**Time Complexity**: **O(1)**
- Get root of max heap: O(1)

### `get_min_rated()`
**Time Complexity**: **O(1)**
- Get root of min heap: O(1)

---

## Summary Table

| Function | Time Complexity | Notes |
|----------|-----------------|-------|
| **Artist Operations** | | |
| adds_artist | O(L) | L = artist name length |
| dels_artist | O(L) | O(1) for SparseSet deletion + O(L) for HashMap deletion |
| finds_artist | O(1) | Direct SparseSet access |
| prints_artists | O(a) | a = number of artists |
| cls_information | O(1) | Constant 100 loops |
| **Song Operations** | | |
| addms_song | O(L1 + L2 + log n) | L1, L2 = name lengths, n = total songs |
| findms_song | O(L + A) | L = song name, A = artist name (with lazy deletion check) |
| delms | O(P + H + R + L) | P = playlists, H = history, R = ratings, L = name |
| searchw | O(C) | C = content length |
| countw | O(C * W) | C = content, W = word length |
| **Playlist Operations** | | |
| addp_playlist | O(1) | Direct HashMap insert |
| addmp_music | O(1) | Direct operations |
| searchp_playlist | O(1) | Direct HashMap get |
| searchmp_music | O(1) | Direct HashMap get |
| delmp_music | O(1) | Mark as deleted |
| showp | O(S log S) | S = songs in playlist (due to sorting) |
| **Broadcast History** | | |
| playm | O(1) | Stack push |
| undo_playm | O(1) | Stack pop |
| **Rating** | | |
| add_rating | O(log n) | Heap bubble-up |
| get_max_rated | O(1) | Root access |
| get_min_rated | O(1) | Root access |

---

## Key Optimization Notes

1. **Artist Deletion**: Uses lazy-deletion; songs remain in global map but are hidden when artist is deleted (O(1) instead of O(k)).
2. **Playlist Display**: Sorts before showing, causing O(S log S) rather than O(S).
3. **Word Counting**: Uses naive string search; can be optimized with KMP (O(C + W)) if needed.
4. **Heap Removal**: Currently rebuilds heap array by filtering; should implement proper deletion for better performance.
