class Solution:
    def compress(self, chars: list[str]) -> int:
        i = 0
        write = 0
        while i < len(chars):
            current = chars[i]
            count = 0
            while i < len(chars) and chars[i] == current:
                count =count+ 1
                i =i+ 1
            chars[write] = current
            write =write+ 1
            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write =write+1
        return write
