class ListNode:
    def __init__(self, x: str | None):
        self.val = x
        self.next = None

class Day2:
    def __init__(self):
        self.colors = ["r", "o", "y", "g", "b", "v"]

    def create_robo_pattern(self):
        dummy = ListNode(None)
        tail = dummy

        for color in self.colors:
            tail.next = ListNode(color)
            tail = tail.next

        head = dummy.next
        tail.next = head
        return head

    def run(self):
        pattern = self.create_robo_pattern()
        robo_path = str(input())
        sorted_path = self.sort_path(robo_path)

        count = 0
        ptr = pattern

        for stop in sorted_path:
            found = False

            while not found:
                count += 1
                ptr = ptr.next

                if stop == ptr.val:
                    found = True

        return count

    def sort_path(self, path):
        #roygbv
        path = list(path)
        rainbow = "rvbgyo"
        path.sort(key=rainbow.index)

        return "".join(path)

if __name__ == "__main__":
    problem = Day2()
    solution = problem.run()
    print(solution)





