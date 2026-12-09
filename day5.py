from inputs import INPUT_STR
import re

class Day5:
    def solve(self):
        buttons = re.findall(r"\[(.*?)\]", INPUT_STR)
        possible_nums = set()

        visited = set()
        stack = [["0"]]
        
        while stack:
            display = stack.pop()
            display_str = "".join(display)

            if display_str in visited:
                continue

            visited.add(display_str)
            possible_nums.add(int(display_str))

            for button in buttons:
                new_display = self.button_press(button, display.copy())
                stack.append(new_display)

        return sum(possible_nums)

    def button_press(self, button, curr_display):
        if button == "bksp":
           curr_display.pop()

           if not curr_display:
                curr_display = ["0"]

        elif button == "oct":
            curr_number = "".join(curr_display)
            num = oct(int(curr_number))[2:]
            display = str(num)

            if len(display) > 4:
                curr_display = list(curr_number)
            else:
                curr_display = list(str(num))

        elif re.fullmatch(r"\d+", button):
            if curr_display == ["0"]:
                curr_display = [button]
            elif len(curr_display) < 4:
                curr_display.append(button)

        elif re.fullmatch(r"\d+->\d+", button):
            old = button[0]
            new = button[-1]

            curr_number = "".join(curr_display)
            curr_number = curr_number.replace(old, new)

            curr_display = list(curr_number)

        elif re.fullmatch(r"\*\d", button):
            curr_number = "".join(curr_display)
            num = int(curr_number)

            multiplier = int(button[1])

            new_display = num * multiplier
            display = str(new_display)
            if len(display) > 4:
                curr_display = list(curr_number)
            else:
                curr_display = list(str(new_display))

        elif re.fullmatch(r"/\d", button):
            curr_number = "".join(curr_display)
            num = int(curr_number)

            divide_by = int(button[1])

            new_display = num // divide_by
            display = str(new_display)
            if len(display) > 4:
                curr_display = list(curr_number)
            else:
                curr_display = list(str(new_display))

        return curr_display


if __name__ == "__main__":
    problem = Day5()
    solution = problem.solve()
    print(solution)