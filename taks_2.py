class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None  

class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def put(self, key, value=None):
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for put: key = {key} must be a non-empty string")
        cur = self.root
        for ch in key:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        if cur.value is None:
            self.size += 1
        cur.value = value

    def get(self, key):
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for get: key = {key} must be a non-empty string")
        cur = self.root
        for ch in key:
            if ch not in cur.children:
                return None
            cur = cur.children[ch]
        return cur.value

    def contains(self, key):
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for contains: key = {key} must be a non-empty string")
        return self.get(key) is not None

    def _collect(self, node, path, out):
        if node.value is not None:
            out.append("".join(path))
        for ch, nxt in node.children.items():
            path.append(ch)
            self._collect(nxt, path, out)
            path.pop()

    def keys(self):
        res = []
        self._collect(self.root, [], res)
        return res

    def keys_with_prefix(self, prefix):
        if not isinstance(prefix, str):
            raise TypeError(f"Illegal argument for keysWithPrefix: prefix = {prefix} must be a string")
        cur = self.root
        for ch in prefix:
            if ch not in cur.children:
                return []
            cur = cur.children[ch]
        res = []
        self._collect(cur, list(prefix), res)
        return res


class Homework(Trie):
    def has_prefix(self, prefix) -> bool:
        if not isinstance(prefix, str):
            raise TypeError("Параметр prefix має бути рядком")
        cur = self.root
        for ch in prefix:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return True  

    def count_words_with_suffix(self, pattern) -> int:
        if not isinstance(pattern, str):
            raise TypeError("Параметр pattern має бути рядком")
        cnt = 0
        for w in self.keys():          
            if w.endswith(pattern):
                cnt += 1
        return cnt


# === перевірка ===
if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat

    print("Tests done")
