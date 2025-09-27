from collections import deque
from tree import Node
from tree import draw_tree


def hex_to_rgb(hex_color):
    """Конвертує HEX-колір у RGB (0-255)."""
    h = hex_color.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    """Конвертує RGB (0-255) у HEX-колір."""
    return f'#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}'


def generate_color_gradient(start_hex, end_hex, steps):
    """Генерує список HEX-кольорів у градієнті від start_hex до end_hex."""
    start_rgb = hex_to_rgb(start_hex)
    end_rgb = hex_to_rgb(end_hex)
    colors = []

    for i in range(steps):
        r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * (i / (steps - 1)))
        g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * (i / (steps - 1)))
        b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * (i / (steps - 1)))
        colors.append(rgb_to_hex((r, g, b)))

    return colors


def apply_traversal_colors(root, traversal_function, start_color="#123456", end_color="#ABCDEF"):
    """Виконує обхід дерева, фарбуючи вузли відповідно до порядку відвідування."""

    def reset_colors(node):
        if node is not None:
            node.color = "skyblue"
            reset_colors(node.left)
            reset_colors(node.right)

    reset_colors(root)

    visited_nodes = traversal_function(root)
    num_steps = len(visited_nodes)

    gradient_colors = generate_color_gradient(
        start_color, end_color, num_steps)

    for i, node in enumerate(visited_nodes):
        node.color = gradient_colors[i]

    return visited_nodes


def dfs_traversal(root):
    """DFS with stack implementation."""
    if root is None:
        return []

    stack = [root]
    visited = []

    while stack:
        current_node = stack.pop()
        visited.append(current_node)

        if current_node.right:
            stack.append(current_node.right)
        if current_node.left:
            stack.append(current_node.left)

    return visited


def bfs_traversal(root):
    """BFS with queue implementation"""
    if root is None:
        return []

    queue = deque([root])
    visited = []

    while queue:
        current_node = queue.popleft()
        visited.append(current_node)

        if current_node.left:
            queue.append(current_node.left)
        if current_node.right:
            queue.append(current_node.right)

    return visited


if __name__ == "__main__":
    # Tree example
    #           0
    #          / \
    #         4   1
    #        / \ /
    #       5  10 3
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)

    apply_traversal_colors(root, dfs_traversal,
                           start_color="#890080", end_color="#94DDF6")
    draw_tree(root, title="DFS Traversal Visualization")

    apply_traversal_colors(root, bfs_traversal,
                           start_color="#004D40", end_color="#ABE5F0")
    draw_tree(root, title="BFS Traversal Visualization")
