class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ''
        for word in strs:
            word_len = len(word)
            encoded_str += str(word_len) + '#' + word
        print(encoded_str)
        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        word_len = ''
        i = 0

        while i < len(s):
            word_len =''
            while s[i] != '#':
                word_len += s[i]
                i += 1   
            i = i + 1
            decoded_strs.append(s[i: i + int(word_len)])
            i = i + int(word_len)  
        
        return decoded_strs
