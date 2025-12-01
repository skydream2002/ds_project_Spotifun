import Data_Structures as ds

min_heap = ds.MinHeap()
max_heap = ds.MaxHeap()

def add_rating(song):
    node = ds.RatingNode(song.get_rating(), song)
    min_heap.insert(node)
    max_heap.insert(node)

def get_max_rated():
    node = max_heap.get_max()
    if not node:
        print("No songs found")
        return
    print(f"Max Rated → {node.song.get_name()} | Rating = {node.rating}")


def get_min_rated():
    node = min_heap.get_min()
    if not node:
        print("No songs found")
        return
    print(f"Min Rated → {node.song.get_name()} | Rating = {node.rating}")
