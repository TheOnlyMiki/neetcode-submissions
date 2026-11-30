

class WordDictionary:
    def __init__(self):
        # 根节点：不代表任何字符
        self.tree_head = {}

    def addWord(self, word: str) -> None:

        cur = self.tree_head

        for c in word:
            if c not in cur:
                cur[c] = {}

            cur = cur[c]

        cur['#'] = word

    def search(self, word: str) -> bool:

        def dfs(node, i):
            if i == len(word):
                return '#' in node

            if word[i] == '.':
                for c in node.keys():
                    if dfs(node[c], i+1):
                        return True

            else:
                if word[i] not in node:
                    return False

                return dfs(node[word[i]], i+1)
                
            return False

        return dfs(self.tree_head, 0)

