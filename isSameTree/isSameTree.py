

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:

    # def dfs(self, nod, tree):
    #     print("cureent node", nod)
    #     self.dfs(nod, tree)
    #     print("exit node ", nod)

    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:

        # print(p.left.val)
        # print(q.left.val)
        # if Not q.val or p.valL:
        #     return False
        # if p.left.val != q.left.val or p.right.val != p.right.val:
        #     return False
        # return True
        if not q and not p:
            return True

        if p and not q or not p and q:
            return False
        if q.val != p.val:
            return False

        return (self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right))

        # return True


treenpde = TreeNode()

soltion = Solution()
p = TreeNode(1, TreeNode(2), TreeNode(3))
q = TreeNode(1, TreeNode(2), TreeNode(3))

print(soltion.isSameTree(p, q))
# soltion.dfs(0, p)
