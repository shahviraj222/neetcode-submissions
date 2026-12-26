class Solution:

    def encode(self, strs: List[str]) -> str:
        # you can do that also adding e after every word
        temp =""
        encoded =""
        for word in strs:
            temp = f"{len(word)}#{word}"
            encoded+=temp
        return encoded      

    def decode(self, s: str) -> List[str]:
        decoded = []
        temp = ""
        word = ""
        num = 0

        for char in s:
            if num == 0:
                if char == "#":
                    num = int(temp)
                    temp = ""
                    if num == 0:
                        decoded.append("")
                else:
                    temp += char
            else:
                word += char
                num -= 1

                if num == 0:
                    decoded.append(word)
                    word = ""

        return decoded



