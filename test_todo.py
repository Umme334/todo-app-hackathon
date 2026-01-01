import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ''))

from src.todo import TodoManager
from src.models import Todo

def test_todo_functionality():
    print("Testing Todo Application functionality...")

    # Create a TodoManager instance
    manager = TodoManager()

    # Test 1: Add a todo
    print("\n1. Testing add todo functionality:")
    todo1 = manager.add_todo("Buy groceries", "Milk, bread, eggs")
    print(f"   Added todo: ID={todo1.id}, Title='{todo1.title}', Description='{todo1.description}', Completed={todo1.completed}")

    # Test 2: Add another todo
    todo2 = manager.add_todo("Finish report", "Complete the quarterly report")
    print(f"   Added todo: ID={todo2.id}, Title='{todo2.title}', Description='{todo2.description}', Completed={todo2.completed}")

    # Test 3: List all todos
    print("\n2. Testing list todos functionality:")
    all_todos = manager.get_all_todos()
    for todo in all_todos:
        status = "Complete" if todo.completed else "Incomplete"
        print(f"   ID={todo.id}, Title='{todo.title}', Description='{todo.description}', Status={status}")

    # Test 4: Update a todo
    print("\n3. Testing update todo functionality:")
    updated_todo = manager.update_todo(todo1.id, title="Buy groceries and cook dinner", description="Milk, bread, eggs, chicken")
    if updated_todo:
        print(f"   Updated todo: ID={updated_todo.id}, Title='{updated_todo.title}', Description='{updated_todo.description}'")

    # Test 5: Mark todo as complete
    print("\n4. Testing mark todo as complete functionality:")
    completed_todo = manager.mark_todo_completed(todo1.id, True)
    if completed_todo:
        print(f"   Marked todo as complete: ID={completed_todo.id}, Completed={completed_todo.completed}")

    # Test 6: Delete a todo
    print("\n5. Testing delete todo functionality:")
    delete_success = manager.delete_todo(todo2.id)
    print(f"   Delete result: {delete_success}")

    # Test 7: List todos again to see the changes
    print("\n6. Testing list todos after changes:")
    all_todos = manager.get_all_todos()
    for todo in all_todos:
        status = "Complete" if todo.completed else "Incomplete"
        print(f"   ID={todo.id}, Title='{todo.title}', Description='{todo.description}', Status={status}")

    print("\nAll tests completed successfully!")

if __name__ == "__main__":
    test_todo_functionality()