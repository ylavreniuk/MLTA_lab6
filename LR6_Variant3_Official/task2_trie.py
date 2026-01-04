
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, word):
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_end = True


class Homework(Trie):

    def has_word(self, word) -> bool:
        if not isinstance(word, str):
            raise TypeError("word must be string")
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end

    def get_words_by_length(self, length):
        if not isinstance(length, int):
            raise TypeError("length must be int")
        result = []

        def dfs(node, current):
            if len(current) == length and node.is_end:
                result.append(current)
            if len(current) >= length:
                return
            for ch, child in node.children.items():
                dfs(child, current + ch)

        dfs(self.root, "")
        return result


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "app", "banana", "cat", "dog"]
    for w in words:
        trie.put(w)

    print(trie.has_word("apple"))
    print(trie.has_word("appl"))
    print(trie.get_words_by_length(3))
