from tree import Node
from tree import draw_tree


def build_tree_from_heap(heap_array, index=0):
    """Builds a binary tree from a heap array representation."""
    if index >= len(heap_array):
        return None

    node = Node(heap_array[index], color="green")

    node.left = build_tree_from_heap(heap_array, 2 * index + 1)
    node.right = build_tree_from_heap(heap_array, 2 * index + 2)

    return node


def visualize_heap(heap_array):
    """Visualizes a binary heap represented as an array."""
    if not heap_array:
        print("Масив купи порожній.")
        return

    root_node = build_tree_from_heap(heap_array)
    draw_tree(root_node, title="Binary Heap Visualization")


if __name__ == "__main__":
    min_heap_array = [1, 4, 3, 7, 8, 5, 10, 15]
    visualize_heap(min_heap_array)
