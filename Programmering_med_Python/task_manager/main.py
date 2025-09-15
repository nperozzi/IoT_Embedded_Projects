import task_manager

task_mgr = task_manager.TaskManager()
task_mgr.add_task("one task")
task_mgr.add_task("another task")

task_mgr.view_tasks()
