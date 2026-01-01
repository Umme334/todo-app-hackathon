from typing import Optional
from src.todo import TodoManager
from src.models import Todo


class TodoCLI:
    """
    Command-line interface for the Todo application.
    """
    def __init__(self):
        self.manager = TodoManager()

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\n" + "="*40)
        print("TODO APPLICATION")
        print("="*40)
        print("1. Add a new todo")
        print("2. List all todos")
        print("3. Update an existing todo")
        print("4. Delete a todo")
        print("5. Mark todo as complete/incomplete")
        print("6. Exit")
        print("="*40)

    def get_user_choice(self) -> int:
        """
        Get and validate user's menu choice.
        """
        while True:
            try:
                choice = int(input("Enter your choice (1-6): "))
                if 1 <= choice <= 6:
                    return choice
                else:
                    print("Please enter a number between 1 and 6.")
            except ValueError:
                print("Please enter a valid number.")

    def add_todo(self):
        """
        Handle adding a new todo.
        """
        try:
            title = input("Enter todo title: ").strip()
            if not title:
                print("Title cannot be empty.")
                return

            description = input("Enter todo description (optional): ").strip()

            todo = self.manager.add_todo(title, description)
            print(f"Todo added successfully with ID: {todo.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def list_todos(self):
        """
        Display all todos in a formatted list.
        """
        todos = self.manager.get_all_todos()

        if not todos:
            print("\nNo todos found.")
            return

        print(f"\n{'ID':<4} {'Title':<20} {'Description':<30} {'Status':<10}")
        print("-" * 70)

        for todo in todos:
            status = "Complete" if todo.completed else "Incomplete"
            print(f"{todo.id:<4} {todo.title[:19]:<20} {todo.description[:29]:<30} {status:<10}")

    def update_todo(self):
        """
        Handle updating an existing todo.
        """
        try:
            todo_id = int(input("Enter the ID of the todo to update: "))

            existing_todo = self.manager.get_todo_by_id(todo_id)
            if not existing_todo:
                print(f"Todo with ID {todo_id} not found.")
                return

            print(f"Current title: {existing_todo.title}")
            new_title = input("Enter new title (press Enter to keep current): ").strip()

            print(f"Current description: {existing_todo.description}")
            new_description = input("Enter new description (press Enter to keep current): ").strip()

            # Use None to indicate no change, or the new value if provided
            title_to_update = new_title if new_title else None
            description_to_update = new_description if new_description else None

            # If user pressed Enter without typing anything, we still want to keep the original
            if new_title == "":
                title_to_update = None
            if new_description == "":
                description_to_update = None

            updated_todo = self.manager.update_todo(todo_id, title_to_update, description_to_update)
            if updated_todo:
                print(f"Todo with ID {todo_id} updated successfully.")
            else:
                print(f"Failed to update todo with ID {todo_id}.")
        except ValueError:
            print("Please enter a valid ID number.")

    def delete_todo(self):
        """
        Handle deleting a todo.
        """
        try:
            todo_id = int(input("Enter the ID of the todo to delete: "))

            success = self.manager.delete_todo(todo_id)
            if success:
                print(f"Todo with ID {todo_id} deleted successfully.")
            else:
                print(f"Todo with ID {todo_id} not found.")
        except ValueError:
            print("Please enter a valid ID number.")

    def mark_todo_status(self):
        """
        Handle marking a todo as complete or incomplete.
        """
        try:
            todo_id = int(input("Enter the ID of the todo to update: "))

            existing_todo = self.manager.get_todo_by_id(todo_id)
            if not existing_todo:
                print(f"Todo with ID {todo_id} not found.")
                return

            current_status = "complete" if existing_todo.completed else "incomplete"
            new_status_input = input(f"Mark as (c)omplete or (i)ncomplete? Current: {current_status} ").strip().lower()

            if new_status_input in ['c', 'complete']:
                new_status = True
            elif new_status_input in ['i', 'incomplete']:
                new_status = False
            else:
                print("Invalid input. Please enter 'c' for complete or 'i' for incomplete.")
                return

            updated_todo = self.manager.mark_todo_completed(todo_id, new_status)
            if updated_todo:
                status = "complete" if updated_todo.completed else "incomplete"
                print(f"Todo with ID {todo_id} marked as {status}.")
            else:
                print(f"Failed to update todo with ID {todo_id}.")
        except ValueError:
            print("Please enter a valid ID number.")

    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Todo Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_todo()
            elif choice == 2:
                self.list_todos()
            elif choice == 3:
                self.update_todo()
            elif choice == 4:
                self.delete_todo()
            elif choice == 5:
                self.mark_todo_status()
            elif choice == 6:
                print("Thank you for using the Todo Application. Goodbye!")
                break

            # Pause to let user see the result before showing the menu again
            input("\nPress Enter to continue...")


def main():
    """
    Main entry point for the application.
    """
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()