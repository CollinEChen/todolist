tasklist = []

def addtask(task):
    """Add a task (string) to the in-memory task list."""
    tasklist.append(task)

def deletetask(task):
    """Remove a task if it exists."""
    if task in tasklist:
        tasklist.remove(task)

def viewtasks():
    """Return a copy of the current task list."""
    return tasklist

def clearalltasks():
    """Clear all tasks."""
    tasklist.clear()


addtask("Buy groceries")
addtask("Walk the dog")



