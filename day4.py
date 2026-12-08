from inputs import INPUT_STR

class Day4:
    def solve(self): 
        # barcodes = INPUT_STR.strip().splitlines()

        barcode = INPUT_STR.replace("\n", "")
        length = len(barcode)
        total = 0

        """ for barcode in barcodes:
            length = len(barcode)
            if "?" * length == barcode:
                total += 1
                continue

            chars = set(barcode)
            if "?" in barcode and len(chars - {"?"}) == 1:
                total += 1
                continue """

        for n in range(1, length + 1):
            if self.works(barcode, n):
                total += n
                break

        return total

    # you can laugh at my dumbass brute force just dont let me see
    # i spent all day trying to understand KMP AND I DONT GET IT

    def works(self, barcode, n):
        # the char in the same index of each slot need to match (? is wildcard)
        slots = [
            list(barcode[start : start + n])
            for start in range(0, len(barcode), n)
        ]
        
        for col in range(n):
            # to keep track of chars in col
            seen = set() # there should only be 1 letter

            for row in slots:
                if col < len(row):
                    char = row[col]

                if char != "?":
                    seen.add(char)

            if len(seen) > 1:
                return False

        return True

# day 2 of working on day 4 pt 1 - finally solved it i want to cry im scared to look at part 2
# omg jk that was easy
                


if __name__ == "__main__":
    problem = Day4()
    solution = problem.solve()
    print(solution)