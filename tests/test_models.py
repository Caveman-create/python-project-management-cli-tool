from models.user import User
from models.task import Task
def test_user():
    u = User("Alex", "a@test.com"); assert u.name=="Alex"
def test_complete():
    t = Task("Do it"); t.complete(); assert t.status=="complete"
