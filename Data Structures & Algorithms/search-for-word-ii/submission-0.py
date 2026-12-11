class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

    def insertWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = TrieNode()
        for word in words:
            trie.insertWord(word)
        
        res, seen = set(), set()
        ROWS, COLS = len(board), len(board[0])

        def dfs(r, c, node, word):
            # traverse board
            if (r < 0 or c < 0 or r == ROWS or c == COLS 
                or (r, c) in seen or board[r][c] not in node.children):
                return
            seen.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.word:
                res.add(word)
            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)
            seen.remove((r, c))
        
        for row in range(ROWS):
            for col in range(COLS):
                dfs(row, col, trie, "")

        return list(res)
        