
import task

class TaskManager():
    tasks = []

    def add_task(self, item):
        new_task = task.Task(item)
        self.tasks.append(new_task)
    
    def remove_task(self, task):
        self.tasks.remove(task)
    
    def view_tasks(self):
        for index, value in enumerate(self.tasks):
            index += 1
            print(f"{index} - {value}")
