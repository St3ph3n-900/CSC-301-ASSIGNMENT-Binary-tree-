
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None
    
    # Insert nodes level by level (for easy testing)
    def insert(self, data):
        new_node = Node(data)
        
        if self.root is None:
            self.root = new_node
            return
        
        from collections import deque
        queue = deque([self.root])
        
        while queue:
            current = queue.popleft()
            
            if current.left is None:
                current.left = new_node
                return
            elif current.right is None:
                current.right = new_node
                return
            else:
                queue.append(current.left)
                queue.append(current.right)

    # 1. IN-ORDER TRAVERSAL (Left → Root → Right)
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)
    
    # 2. PRE-ORDER TRAVERSAL (Root → Left → Right)
    def preorder(self, root):
        if root:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)
    
    # 3. POST-ORDER TRAVERSAL (Left → Right → Root)
    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    # CALCULATE HEIGHT OF THE TREE
    def height(self, root):
        if root is None:
            return 0
        else:
            left_height = self.height(root.left)
            right_height = self.height(root.right)
            
            return 1 + max(left_height, right_height)

# =============== DRIVER CODE / TESTING ===============
if __name__ == "__main__":
    bt = BinaryTree()
    
    # Creating this tree:
    #       1
    #      / \
    #     2   3
    #    / \   \
    #   4   5   6
    #            \
    #             7
    
    data_list = [1, 2, 3, 4, 5, None, 6, None, None, None, None, None, None, 7]
    
    for data in data_list:
        if data is not None:
            bt.insert(data)
    
    print("In-order Traversal   :", end=" ")
    bt.inorder(bt.root)
    print()
    
    print("Pre-order Traversal  :", end=" ")
    bt.preorder(bt.root)
    print()
    
    print("Post-order Traversal :", end=" ")
    bt.postorder(bt.root)
    print()

    print(f"Height (node count)  : {bt.height(bt.root)} nodes")
