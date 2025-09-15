

STUTUS = ("Not started", "Ongoing", "Done")
PRIORITY = ("Low", "Medium", "High")

class Task:
    
    def __init__(self, name, prio = PRIORITY[1], status = STUTUS[0]):
        self._name = name
        self._priority = prio
        self._status = status

    def __str__(self):
        return f"Task: {self._name}    Priority: {self._priority}    Status: {self._status}"

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        if name == None:
            print("Error: in name")
        else:
            self._name = name
    
    @property
    def priority(self):
        return self._priority

    @property
    def status(self):
        return self._status
    
    @status.setter
    def status(self, status):
        self._status = status

    def update_priority(self, new_prio):
        self._priority = new_prio


def main():
    task01 = Task("do something")
    task02 = Task("A little longer string")
    print(task01)
    print(task02)

if __name__ == "__main__":
    main()
