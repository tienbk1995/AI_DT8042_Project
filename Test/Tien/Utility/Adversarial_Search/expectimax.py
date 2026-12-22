def expectimax(node):

    node_type = node["type"]

    # Terminal node
    if node_type == "terminal":
        return node["value"]

    # MAX node
    if node_type == "max":
        return max(
            expectimax(child)
            for child in node["children"]
        )

    # MIN node
    if node_type == "min":
        return min(
            expectimax(child)
            for child in node["children"]
        )

    # CHANCE node
    if node_type == "chance":
        return sum(
            probability * expectimax(child)
            for probability, child in node["outcomes"]
        )


# Example: Action A
action_a = {
    "type": "chance",
    "outcomes": [
        (0.25, {"type": "terminal", "value": 10}),
        (0.75, {"type": "terminal", "value": 0})
    ]
}

# Example: Action B
action_b = {
    "type": "chance",
    "outcomes": [
        (0.50, {"type": "terminal", "value": 4}),
        (0.50, {"type": "terminal", "value": 2})
    ]
}

# Our agent chooses between A and B
game_tree = {
    "type": "max",
    "children": [action_a, action_b]
}

print(expectimax(game_tree))