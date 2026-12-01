from typing import Optional

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        cloned = {}

        def clone(n: Node | None) -> Node | None:
            if n.val in cloned:
                return cloned[n.val]

            copy = Node(n.val)
            cloned[n.val] = copy

            for neighboor in n.neighbors:
                copy.neighbors.append(clone(neighboor))
            
            return copy

        return clone(node)