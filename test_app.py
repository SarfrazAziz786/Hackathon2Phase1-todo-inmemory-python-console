#!/usr/bin/env python3
"""
Quick test to validate the todo application functionality.
"""
import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from models.todo_item import TodoItem
from services.todo_service import TodoService


def test_todo_functionality():
    """Test all todo functionality."""
    print("Testing Todo Application functionality...")

    # Create a service instance
    service = TodoService()

    # Test 1: Add a todo
    print("\n1. Testing Add Todo...")
    todo1 = service.add_todo("Test task 1", "This is a test task")
    print(f"   Added: {todo1}")
    assert todo1.title == "Test task 1"
    assert todo1.description == "This is a test task"
    assert todo1.completed == False
    assert todo1.id == 1
    print("   ✓ Add Todo test passed")

    # Test 2: Add another todo
    print("\n2. Testing Add Another Todo...")
    todo2 = service.add_todo("Test task 2")
    print(f"   Added: {todo2}")
    assert todo2.title == "Test task 2"
    assert todo2.description is None
    assert todo2.completed == False
    assert todo2.id == 2
    print("   ✓ Add Another Todo test passed")

    # Test 3: Get all todos
    print("\n3. Testing Get All Todos...")
    all_todos = service.get_all_todos()
    print(f"   All todos: {len(all_todos)}")
    assert len(all_todos) == 2
    print("   ✓ Get All Todos test passed")

    # Test 4: Get todo by ID
    print("\n4. Testing Get Todo By ID...")
    retrieved_todo = service.get_todo_by_id(1)
    print(f"   Retrieved: {retrieved_todo}")
    assert retrieved_todo is not None
    assert retrieved_todo.id == 1
    assert retrieved_todo.title == "Test task 1"
    print("   ✓ Get Todo By ID test passed")

    # Test 5: Update todo
    print("\n5. Testing Update Todo...")
    updated_todo = service.update_todo(1, "Updated task 1", "Updated description")
    print(f"   Updated: {updated_todo}")
    assert updated_todo is not None
    assert updated_todo.title == "Updated task 1"
    assert updated_todo.description == "Updated description"
    print("   ✓ Update Todo test passed")

    # Test 6: Toggle completion
    print("\n6. Testing Toggle Completion...")
    toggled_todo = service.toggle_completion(1)
    print(f"   Toggled: {toggled_todo}")
    assert toggled_todo is not None
    assert toggled_todo.completed == True
    print("   ✓ Toggle Completion test passed")

    # Test 7: Get completed/pending todos
    print("\n7. Testing Get Completed/Pending Todos...")
    completed = service.get_completed_todos()
    pending = service.get_pending_todos()
    print(f"   Completed: {len(completed)}")
    print(f"   Pending: {len(pending)}")
    assert len(completed) == 1
    assert len(pending) == 1
    print("   ✓ Get Completed/Pending Todos test passed")

    # Test 8: Delete todo
    print("\n8. Testing Delete Todo...")
    delete_success = service.delete_todo(2)
    print(f"   Delete success: {delete_success}")
    assert delete_success == True
    remaining_todos = service.get_all_todos()
    print(f"   Remaining todos: {len(remaining_todos)}")
    assert len(remaining_todos) == 1
    print("   ✓ Delete Todo test passed")

    print("\n🎉 All tests passed! Todo application is working correctly.")


if __name__ == "__main__":
    test_todo_functionality()