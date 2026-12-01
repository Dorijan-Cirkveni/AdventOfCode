import os
from pathlib import Path

def write_anywhere(output:str,relative_path:str):
    # Resolve path to absolute, create directory when needed, then write to file
    # (use "w" tag for writing)
    return


class AdventCodeEntry:
    def __init__(self, task:object, second_part:bool=False):
        self.task = str(task)
        self.second_part = second_part

    @staticmethod
    def read(filepath)->list[str]:
        abspath=Path(filepath).resolve()
        M = None
        try:
            file = open(abspath, 'r')
            M = file.read().split('\n')
            file.close()
        except Exception as err:
            print(err)
        return M

    @staticmethod
    def process_1(data:list[str]):
        return len(data)

    @staticmethod
    def process_2(data:list[str]):
        return len("".join(data))

    def process(self,data:list[str]):
        if self.second_part:
            return AdventCodeEntry.process_1(data)
        else:
            return AdventCodeEntry.process_1(data)

    def runprocess_withinputfrom(self,suffix:str=""):
        inputbase = f"../inputs/{self.task}{suffix}.txt"
        data = AdventCodeEntry.read(inputbase)
        if data is None:
            return
        result = self.process(data)
        added = "_2" if self.second_part else "_1"
        output_base = f"../outputs/{self.task}{suffix}{added}.txt"
        abspath=Path(output_base).resolve()
        with open(abspath, "w") as file:
            file.write(str(result))
        print(f"Result for {suffix}: {result}")
def main():
    test = AdventCodeEntry("entry")
    test.runprocess_withinputfrom()
    test.second_part=True
    test.runprocess_withinputfrom()

    test.task = "test"

if __name__ == '__main__':
    main()
