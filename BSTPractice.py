class Node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None
class BST:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
            temp=self.root

            while True:
                if new_node.data<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=new_node
                        return
                    temp=temp.right

    def inorder(self,temp):
        if temp is None:
            return
        else:
            self.inorder(temp.left)
            print(temp.data, end=" ")
            self.inorder(temp.right)
        
    def preorder(self,temp):
        if temp is None:
            return
        else:
            print(temp.data,end=" ")
            self.preorder(temp.left)
            self.preorder(temp.right)

    def postorder(self,temp):
        if temp is None:
            return
        else:
            self.postorder(temp.left)
            self.postorder(temp.right)
            print(temp.data,end=" ")

    def search(self,key):
        temp=self.root
        while temp:
            if temp.data==key:
                return True
            elif key<temp.data:
                temp=temp.left
            else:
                temp=temp.right
        return False
    def delete(self,temp,value):
        if temp is None:
            return temp 
        if value<temp.data:
            temp.left=self.delete(temp.left,value)
        elif value>temp.data:
            temp.right=self.delete(temp.right,value)
        else:
            if temp.left is None:
                return temp.right
            if temp.right is None:
                return temp.left
            
            succ=self.get_successor(temp)
            temp.data=succ.data
            temp.right=self.delete(temp.right,succ.data)
        return temp 
    def get_successor(self,temp):
        temp=temp.right
        while temp.left is not None:
            temp=temp.left
        return temp

bst=BST()
nob=[20,30,10,5,40,55,2]

for i in nob:
    bst.insert(Node(i))

print("Inorder:")
bst.inorder(bst.root)
print("\nPreorder:")
bst.preorder(bst.root)
print("\nPostorder:")
bst.postorder(bst.root)
print("\nSearch 30:")

if bst.search(30):
    print("\n Found")
else:
    print("\n Not Found")

bst.delete(bst.root,55)
print("\nAfter deleting a node")
bst.inorder(bst.root)