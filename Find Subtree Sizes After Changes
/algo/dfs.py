def dfs(node, tree):
    print("entrte:" ,node)

    for child in tree[node]:
        print("current :", child)
        print(tree)
        dfs(child, tree)
    print("leave:", node)


tree = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": [],
    "E": [],
    "F": [],
    "G": []
}

dfs("A", tree)
