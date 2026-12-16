class Project:
    """One-to-many: Project -> Tasks"""
    _id_counter = 1
    def __init__(self, title, description="", due_date="", owner=""):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner = owner
        self.id = Project._id_counter
        Project._id_counter += 1
        self.tasks = []

    def __str__(self):
        return f"{self.id}: {self.title} | Owner: {self.owner} | Due: {self.due_date}"

    def to_dict(self):
        return {"id": self.id, "title": self.title, "description": self.description, "due_date": self.due_date, "owner": self.owner}
    @classmethod
    def from_dict(cls, data):
        p = cls(data["title"], data.get("description",""), data.get("due_date",""), data.get("owner",""))
        p.id = data["id"]
        return p
