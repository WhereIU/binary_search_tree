class TreeNode:
    def __init__(self, key, data):
        self.right = None
        self.left = None
        self.key = key
        self.data = data

    def get_key(self):
        return self.key

    def get_data(self):
        return self.data

    def get_left_node(self):
        return self.left

    def get_right_node(self):
        return self.right

    def set_right_node(self, node):
        self.right = node

    def set_left_node(self, node):
        self.left = node


class BinarySearchTree:
    def __init__(self):
        self.TreeNode = TreeNode
        self.root = None

    def __create_new_node(self, key, value):
        return self.TreeNode(key, value)

    def __get_node_key(self, node):
        return node.get_key()

    def __get_node_data(self, node):
        return node.get_data()

    def __get_right_node(self, node):
        return node.get_right_node()

    def __get_left_node(self, node):
        return node.get_left_node()

    def __search_node(self, key, node=None):
        if node is None:
            return None
        
        node_key = self.__get_node_key(node)
        
        if key == node_key:
            return node
        elif key < node_key:
            return self.__search_node(key, self.__get_left_node(node))
        else:
            return self.__search_node(key, self.__get_right_node(node))

    def __insert_recursive(self, key, value, node):
        if key < self.__get_node_key(node):
            left_child = self.__get_left_node(node)
            if left_child:
                return self.__insert_recursive(key, value, left_child)
            else:
                node.set_left_node(self.__create_new_node(key, value))
                return True
        elif key > self.__get_node_key(node):
            right_child = self.__get_right_node(node)
            if right_child:
                return self.__insert_recursive(key, value, right_child)
            else:
                node.set_right_node(self.__create_new_node(key, value))
                return True
        else:
            return False

    def __find_min_node(self, node):
        current = node
        while current and self.__get_left_node(current):
            current = self.__get_left_node(current)
        return current

    def __delete_recursive(self, key, node):
        if node is None:
            return node

        node_key = self.__get_node_key(node)
        
        if key < node_key:
            node.left = self.__delete_recursive(key, self.__get_left_node(node))
        elif key > node_key:
            node.right = self.__delete_recursive(key, self.__get_right_node(node))
        else:
            if self.__get_left_node(node) is None:
                return self.__get_right_node(node)
            elif self.__get_right_node(node) is None:
                return self.__get_left_node(node)
            
            min_node = self.__find_min_node(self.__get_right_node(node))
            node.key = min_node.key
            node.data = min_node.data
            node.right = self.__delete_recursive(min_node.key, self.__get_right_node(node))
        
        return node

    def __height_recursive(self, node):
        if node is None:
            return 0
        left_height = self.__height_recursive(self.__get_left_node(node))
        right_height = self.__height_recursive(self.__get_right_node(node))
        return max(left_height, right_height) + 1

    def __is_balanced_recursive(self, node):
        if node is None:
            return True, 0
        
        left_balanced, left_height = self.__is_balanced_recursive(self.__get_left_node(node))
        right_balanced, right_height = self.__is_balanced_recursive(self.__get_right_node(node))
        
        balanced = (left_balanced and right_balanced and 
                   abs(left_height - right_height) <= 1)
        
        return balanced, max(left_height, right_height) + 1

    def insert(self, key, value):
        if self.root is None:
            self.root = self.__create_new_node(key, value)
            return True
        return self.__insert_recursive(key, value, self.root)

    def search(self, key):
        key_node = self.__search_node(key, self.root)
        return self.__get_node_data(key_node) if key_node else None

    def delete(self, key):
        if self.root is None:
            return False
        
        if self.__search_node(key, self.root) is None:
            return False
        
        self.root = self.__delete_recursive(key, self.root)
        return True

    def height(self):
        return self.__height_recursive(self.root)

    def is_balanced(self):
        balanced, _ = self.__is_balanced_recursive(self.root)
        return balanced
