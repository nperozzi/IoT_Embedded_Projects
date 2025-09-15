
import task

class TaskManager():
    tasks = []

    def add_task(self, str_item):
        new_task = task.Task(str_item)
        self.tasks.append(new_task)
    
    def remove_task(self, str_item):
        for value in self.tasks:
            if value.name == str_item:
                self.tasks.remove(value)
                break
        else:
            print("Remove: Task not found")

    
    def view_tasks(self):
        for index, value in enumerate(self.tasks):
            index += 1
            print(f"{index} - {value}")

    def view_pending_tasks(self):
        for value in self.tasks:
            if value.status == "Not started" or value.status == "Ongoing":
                print(f"* Task: {value.name}  Status: {value.status}")

#    def sort_tasks_by_priority(self):

