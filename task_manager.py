from pathlib import Path
from datetime import datetime
import json

DATA_FILE = Path(__file__).parent / "task.json"


class Task:
    def __init__(self, title, priority= "Medium", done=False, created_at= None):
        self.title = title
        if created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d")
        else:
            self.created_at = created_at
        self.done = done
        self.priority = priority

    def mark_done(self):
        self.done = True

    def to_dict(self):
        DICT = {"Title" : self.title, "Priority" : self.priority, "Done" : self.done, "Created At" : self.created_at}
        return DICT
    def __str__(self):
        status = "x" if self.done else " "
        return f"[{status}] {self.title} ({self.priority}) - {self.created_at}."
    
class TaskManager:
    def __init__(self, filepath):
        self.filepath = filepath
        self.tasks = []
        self.load_tasks()
        

    def load_tasks(self):
        try:
            with open (self.filepath, "r") as f:
                raw = json.load(f)
                for item in raw:
                    self.tasks.append(Task(item["Title"], item["Priority"], item["Done"], item["Created At"]))
        except (FileNotFoundError, json.decoder.JSONDecodeError):
            return

    def save_tasks(self):
        data = [t.to_dict() for t in self.tasks]
        with open (self.filepath, "w") as f:
            json.dump(data, f, indent = 2)


    def add_tasks(self, title, priority):
        new_task = Task(title, priority)
        self.tasks.append(new_task)
        self.save_tasks()

    def list_tasks(self):
        if not self.tasks:
            print("No tasks yet.")
            return
        else:
            for i, task in enumerate(self.tasks, start = 1):
                print(f"{i}. {task}")
    def complete_task(self, index):
        if 1<= index<= len(self.tasks):
            task = self.tasks[index - 1]
            task.mark_done()
            self.save_tasks()
        else:
            print("Invalid.")

if __name__ == "__main__":
    manager = TaskManager(DATA_FILE)
    while True:
        print("""What do you want to do today?
        1. Add Task
        2. View Tasks
        3. Mark Task Done
        4. Quit""")
        choose = input("Enter what you want to do today(1/2/3/4):").strip()
        if choose == "1":
            title = input("Enter the kind of task:")
            priority = input("Enter the priority of the task:").strip() or "Medium"
            manager.add_tasks(title, priority)
            print("The task is saved successfully.")
        elif choose == "2":
            manager.list_tasks()
        elif choose == "3":
            manager.list_tasks()
            try:
                number = int(input("Enter the task number:"))
                manager.complete_task(number)

            except ValueError:
                print("Invalid.")
        elif choose == "4":
            print("Quiting.")
            break
        else:
            print("Invalid.")


        