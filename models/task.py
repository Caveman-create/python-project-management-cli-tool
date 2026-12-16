class Task:
    """Task belongs to a project, assigned to a user."""
    _id_counter = 1
    def __init__(self, title, project="", assigned_to="", status="pending"):
        self.title = title
        self.project = project
        self.assigned_to = assigned_to
        self.status = status
        self.id = Task._id_counter
        Task._id_counter += 1

    def complete(self):
        """Mark task as complete."""
        self.status = "complete"

    def __str__(self):
        return f"{self.id}: {self.title} | Project: {self.project} | To: {self.assigned_to} | {self.status}"

    def to_dict(self):
        return {"id": self.id, "title": self.title, "project": self.project, "assigned_to": self.assigned_to, "status": self.status}
    @classmethod
    def from_dict(cls, data):
        t = cls(data["title"], data.get("project",""), data.get("assigned_to",""), data.get("status","pending"))
        t.id = data["id"]
        return t
