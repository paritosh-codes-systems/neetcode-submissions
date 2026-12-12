class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        cur = self.root
        for w in word:
            i = ord(w) - ord("a")
            if i not in cur.children:
                cur.children[i] = TrieNode()
            
            cur = cur.children[i]
        cur.endOfWord = True

    def search(self, word: str) -> bool:
        cur = self.root
        for w in word:
            i = ord(w) - ord("a")
            if i not in cur.children:
                return False
            cur = cur.children[i]     
        
        return cur.endOfWord
        

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for w in prefix:
            i = ord(w) - ord("a")
            if i not in cur.children:
                return False
            cur = cur.children[i]     
        
        return True
        
        