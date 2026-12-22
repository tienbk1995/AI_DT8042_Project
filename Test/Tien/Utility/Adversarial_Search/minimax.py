def minimax(node, maximizing_player):
    # Terminal node: return its utility
    if isinstance(node, int):
        return node

    if maximizing_player:
        best_value = float("-inf")

        for child in node:
            value = minimax(child, False)
            best_value = max(best_value, value)

        return best_value

    else:
        best_value = float("inf")

        for child in node:
            value = minimax(child, True)
            best_value = min(best_value, value)

        return best_value


# Game tree:
#           MAX
#          /   \
#        MIN   MIN
#       / \    / \
#      3   5  2   9

tree = [[3, 5], [2, 9]]

result = minimax(tree, True)

print("Best utility:", result)