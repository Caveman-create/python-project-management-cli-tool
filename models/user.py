class Person:
    """Base class for people in the system."""
    def __init__(self, name, email=""):
        self.name = name
        self.email = email

class User(Person):
    """A user who owns projects. Inherits from Person."""
    _id_counter = 1
    def __init__(self, name, email=""):
        super().__init__(name, email)
        self.id = User._id_counter
        User._id_counter += 1
        self.projects = []

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty")
        self._name = value.strip()

    def __str__(self):
        return f"{self.id}: {self.name} ({self.email})"

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}
    @classmethod
    def from_dict(cls, data):
        u = cls(data["name"], data.get("email", ""))
        u.id = data["id"]
        return u
