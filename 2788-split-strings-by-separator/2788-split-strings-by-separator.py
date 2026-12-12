class Solution:
    def splitWordsBySeparator(self, words: List[str], separator: str) -> List[str]:
        result = []
        for i in range(len(words)):
            sep_index = 0
            for j in range(len(words[i])):
                if words[i][j] == separator:
                    if words[i][sep_index:j] != "":
                        result.append(words[i][sep_index:j])
                    sep_index = j+1
            if words[i][sep_index:] != "":
                result.append(words[i][sep_index:])
        return result


        