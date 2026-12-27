def set_priority(task, priority):
	allowed_priorities = ["Low", "Medium", "High"]

	task["priority"] = priority
	return task


def get_high_priority(tasks):
	return [
		task for task in tasks
		if task.get("priority") == "High"
	]


