class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = []
        for i in strs:
            encoded_string.append(str(len(i)))
            encoded_string.append("#")
            encoded_string.append(i)

        return ''.join(encoded_string)


    def decode(self, s: str) -> List[str]:
        answer = []
        count = 0
        start = 0
        while count < len(s):
            if s[count] == "#":
                length = int(s[start:count])
                word = s[(count+1):(count+1+length)]
                answer.append(word)
                count = count + length + 1
                start = count
            else:
                count = count + 1
        return answer


