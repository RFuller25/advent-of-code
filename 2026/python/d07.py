class Point:
    def __init__(self, name: str, x: int, y: int):
        self.name = name
        self.x = x
        self.y = y
    def __str__(self):
        return f"{self.name} @ {self.x},{self.y}"

    __repr__ = __str__

class Instruction:
    def __init__(self, target: str, type: str, content):
        self.target = target
        self.type = type
        self.content = content
        if self.type == "at":
            self.refrences = []
        else:
            if self.type == "from":
                self.refrences = [self.content.split()[-1]]
            else:
                words = self.content.split()
                self.refrences = [words[-1], words[0]]

    def __str__(self):
        return f"{self.target}@{self.content} - {self.type}"

    __repr__ = __str__

    @classmethod
    def is_at(cls, x: Instruction):
        return x.type == "at"

    
    @classmethod
    def from_str(cls, s: str):
        spl = s.split(" ")
        if s.find("between") != -1:
            return cls(spl[0], "between", " ".join(spl[3:6]))
        elif "from" in s:
            return cls(spl[0], "from", " ".join(spl[2:5]))
        else:
            return cls(spl[0], "at", spl[-1])

with open('i7') as f:
    inp = f.read().strip()

instructions = [Instruction.from_str(s) for s in inp.split("\n")]

point_library: dict[str, Point] = {}

for i in list(filter(Instruction.is_at, instructions)):
    point_library[i.target] = Point(i.target, int(i.content.split(",")[0]), int(i.content.split(",")[1]))
    instructions.remove(i)

while len(instructions) > 0:
    i = instructions.pop(0)

    if i.type == "from":
        if i.refrences[0] not in point_library and i.target not in point_library:
            instructions.append(i)
            continue
        elif i.target not in point_library:
            ref = point_library[i.refrences[0]]
            point_library[i.target] = Point(i.target, ref.x + int(i.content.split(",")[0]), ref.y + int(i.content.split()[0].split(",")[1]))
        else:
            ref = point_library[i.target]
            point_library[i.refrences[0]] = Point(i.refrences[0], ref.x - int(i.content.split(",")[0]), ref.y - int(i.content.split()[0].split(",")[1]))

    elif i.type == "between":
        try:
            a = point_library[i.refrences[0]]
            b = point_library[i.refrences[1]]
            point_library[i.target] = Point(i.target, (a.x + b.x) // 2, (a.y + b.y) // 2)
        except KeyError:
            a = point_library.get(i.refrences[0])
            b = point_library.get(i.refrences[1])
            t = point_library.get(i.target)
            if t is None or (a is None and b is None):
                instructions.append(i)
                continue
            elif a is None:
                point_library[i.refrences[0]] = Point(i.refrences[0], b.x - ((b.x - t.x) * 2), b.y - ((b.y - t.y)* 2))
            else:
                point_library[i.refrences[1]] = Point(i.refrences[1], a.x - ((a.x - t.x) * 2), a.y - ((a.y - t.y) * 2))
    if "X" in point_library:
        break
    print(f"\r{len(instructions)}", end="")
print(point_library["SHOVEL"])