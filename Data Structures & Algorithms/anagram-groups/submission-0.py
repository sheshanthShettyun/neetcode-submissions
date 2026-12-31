class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups ={}

        for words in strs:
            key = "".join(sorted(words))

            if key in groups:
                groups[key].append(words)

            else:
                groups[key]=[words]

        return list(groups.values())
        