
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # 1. Insert score
    def insert(self, root, data):

        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)

        elif data > root.data:
            root.right = self.insert(root.right, data)

        return root

    # 2. Display scores in ascending order
    def inorder(self, root):

        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # 3. Find lowest score
    def lowest(self):
        temp = self.root

        if temp is None:
            print("Tree is empty!")
            return

        while temp.left is not None:
            temp = temp.left

        print("Lowest Score:", temp.data)

    # 3. Find highest score
    def highest(self):
        temp = self.root

        if temp is None:
            print("Tree is empty!")
            return

        while temp.right is not None:
            temp = temp.right

        print("Highest Score:", temp.data)

    # 4. Count students scoring above 50
    def count_above_50(self, root):

        if root is None:
            return 0

        count = 0

        if root.data > 50:
            count = 1

        return (count +
                self.count_above_50(root.left) +
                self.count_above_50(root.right))

    # 5. Search a score
    def search(self, root, key):

        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)

    # Find minimum node in a subtree
    def min_node(self, root):
        while root.left is not None:
            root = root.left
        return root

    # 6. Delete a score
    def delete(self, root, key):

        if root is None:
            return None

        if key < root.data:
            root.left = self.delete(root.left, key)

        elif key > root.data:
            root.right = self.delete(root.right, key)

        else:
            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            if root.right is None:
                return root.left

            # Case 3: Two children
            temp = self.min_node(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    # 7. Find average score
    def average(self):
        scores = []

        def collect(root):
            if root is not None:
                collect(root.left)
                scores.append(root.data)
                collect(root.right)

        collect(self.root)

        if len(scores) == 0:
            print("Tree is empty!")
        else:
            avg = sum(scores) / len(scores)
            print("Average Score:", avg)


# Main program
tree = BST()

scores = [45, 78, 32, 89, 56, 92,
          67, 34, 85, 73, 61, 98]

# Insert all scores
for score in scores:
    tree.root = tree.insert(tree.root, score)

print("Ascending Order:")
tree.inorder(tree.root)

print("\n\nLowest and Highest:")
tree.lowest()
tree.highest()

print("\nCount Above 50:")
print(tree.count_above_50(tree.root))

print("\nSearch Score:")
if tree.search(tree.root, 67):
    print("Score Found!")
else:
    print("Score Not Found!")

print("\nDelete Score 67:")
tree.root = tree.delete(tree.root, 67)

print("After Deletion:")
tree.inorder(tree.root)

print("\n\nAverage Score:")
tree.average()
