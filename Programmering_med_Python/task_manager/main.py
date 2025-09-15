import task_manager

task_mgr = task_manager.TaskManager()
task_mgr.add_task("one task")
task_mgr.add_task("another task")
task_mgr.remove_task("one task")
task_mgr.add_task("Third task")

task_mgr.tasks[0].status = "Done"

task_mgr.view_tasks()
print()
task_mgr.view_pending_tasks()
