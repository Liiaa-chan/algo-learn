# Menggunakan Fucntion
class Parentheses:
    def __init__(self):
        # Membuat pasangan di dictionary
        self.pairs = {")":"(", "]": "[", "}":"{"}

    # Fungsi untuk Pengecekan Pasangan
    def isValid(self, s: str) -> bool:
        # Tempat untuk menyimpan data dan pasangannya
        stack = []
        # Loop untuk setiap karakter dalam string 
        for char in s:
            # Cek jika karakternya adalah penutup maka pop karena pasangan benar
            if char in self.pairs:
                # Cek jika stack kosong maka lewati atau jika bukan pasangan maka lewati dalam artian false
                if not stack or stack[-1] != self.pairs[char]:
                    return False
                stack.pop()
            # Jika karakter adalah pembuka maka tambahkan ke stack
            else:
                stack.append(char)

        return len(stack) == 0
