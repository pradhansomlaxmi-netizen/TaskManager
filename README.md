# Task Manager CLI (OOP)

A command-line task manager built with Python using **Object-Oriented Programming (OOP)** and persistent JSON storage. Designed to separate individual task logic from list management and file I/O.

## Features

- **Object-Oriented Architecture:** Clean separation between the `Task` model (single item state and behavior) and the `TaskManager` controller (storage, listing, and updates).
- **Persistent JSON Storage:** Automatically loads saved tasks on startup and writes changes to `task.json` after every addition or completion.
- **Error Handling:** Gracefully handles missing or corrupted JSON files (`FileNotFoundError`, `JSONDecodeError`) and invalid menu/task number inputs (`ValueError`).
- **Auto-Dated Tasks:** Automatically timestamps newly created tasks with the current date (`YYYY-MM-DD`) when no creation date is provided.
- **Human-Readable CLI Output:** Displays tasks with status checkboxes (`[ ]` / `[x]`), priority, and creation date via `__str__`.

## How the Code Works

### 1. Imports & Path Anchoring
- `pathlib.Path`: Anchors `DATA_FILE` (`task.json`) to the script's own directory using `Path(__file__).parent`, so the script works regardless of which terminal folder it is launched from.
- `datetime`: Generates default creation dates formatted as `YYYY-MM-DD`.
- `json`: Serializes and deserializes task lists between Python dictionaries and `task.json`.

### 2. The `Task` Class (Single Task Model)
Represents an individual task and bundles its data with the methods that operate on it:
- **`__init__(self, title, priority="Medium", done=False, created_at=None)`**: Stores `title`, `priority`, `done`, and `created_at`. If `created_at` is `None`, it automatically sets today's date.
- **`mark_done(self)`**: Updates `self.done` to `True`.
- **`to_dict(self)`**: Converts the `Task` object into a plain Python dictionary (`Title`, `Priority`, `Done`, `Created At`) so `json.dump()` can save it.
- **`__str__(self)`**: Returns a formatted string representing the task (`[x] Title (Priority) - YYYY-MM-DD.` when complete, `[ ]` when pending).

### 3. The `TaskManager` Class (Collection & Storage Controller)
Manages the list of `Task` objects and handles reading/writing `task.json`:
- **`__init__(self, filepath)`**: Stores `self.filepath`, initializes `self.tasks = []`, and automatically calls `self.load_tasks()` on startup.
- **`load_tasks(self)`**: Reads `task.json` inside a `try/except` block catching `FileNotFoundError` and `JSONDecodeError`. Reconstructs each saved dictionary back into a `Task` object and appends it to `self.tasks`.
- **`save_tasks(self)`**: Uses a list comprehension (`[t.to_dict() for t in self.tasks]`) to convert all `Task` objects into dictionaries and writes them to `task.json` with `indent=2`.
- **`add_tasks(self, title, priority)`**: Instantiates a new `Task`, appends it to `self.tasks`, and immediately saves to disk.
- **`list_tasks(self)`**: Prints `"No tasks yet."` if empty; otherwise iterates with `enumerate(self.tasks, start=1)` to display numbered tasks using `Task.__str__`.
- **`complete_task(self, index)`**: Validates that the 1-based index is in range (`1 <= index <= len(self.tasks)`), retrieves the corresponding `Task`, calls `task.mark_done()`, and persists the update. Prints `"Invalid."` if out of range.

### 4. CLI Entry Point (`if __name__ == "__main__":`)
Initializes `manager = TaskManager(DATA_FILE)` and runs a continuous `while True:` menu loop:
1. **Add Task:** Prompts for task title and priority, then calls `manager.add_tasks(title, priority)`.
2. **View Tasks:** Calls `manager.list_tasks()`.
3. **Mark Task Done:** Displays current tasks, parses the user's integer selection inside a `try/except ValueError` block, and calls `manager.complete_task(number)`.
4. **Quit:** Exits the loop cleanly.

## How to Run

1. Make sure Python 3 is installed.
2. Open a terminal inside the project folder and run:

```bash
python task_manager.py