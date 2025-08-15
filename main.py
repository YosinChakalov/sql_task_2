import asyncio

from logic import (registration,login,create_task,get_tasks,update_tasks,get_task_by_id,delete_task)
from database import DatabaseConfig

login_status = False

async def main():
    db = DatabaseConfig(
        user='postgres',
        password='0022061612009',
        db_name='todo'
    )

    await db.connect()
    await db.create_tables()

    while True:
        print("""
        1. Registration
        2. Login
        3. Logout
        """)
        choice = input('Choose one: ')
        if choice == '1':
            username = input('Enter your username: ')
            password = input('Enter your password: ')
            await registration(db, username, password)
        elif choice == '2':
            username = input('Enter your username: ')
            password = input('Enter your password: ')
            logged_user_id = await login(db, username, password)
            if logged_user_id:
                global login_status
                login_status = True

        elif choice=='3':
            break

        while login_status:
            print("""
            1. Add task
            2. Get all tasks
            3. Update task
            4. Delete task
            5. Get task by id
            6. Logout
            """)
            choice = input('Choose one: ')
            if choice == '1':
                title = input('Enter your title: ')
                description = input('Enter your description: ')
                await create_task(db, title, description, logged_user_id['id'])

            elif choice == '2':
                tasks = await get_tasks(db, logged_user_id['id'])
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. ({task['id']}) {task['title']} - {task['description']}")

            elif choice == '3':
                task_id = int(input('Enter task id: '))
                title = input('Enter your new title: ')
                description = input('Enter your new description: ')
                await update_tasks(db, task_id, title, description)

            elif choice == '4':
                task_id = int(input('Enter task id to delete: '))
                await delete_task(db, task_id)
                11
            elif choice == '5':
                task_id = int(input('Enter task id: '))
                task = await get_task_by_id(db, task_id)
                if task:
                    print(f"({task['id']}) {task['title']} - {task['description']}")
                else:
                    print("Task not found or you have no access.")

            elif choice == '6':
                print("You logged out!")
                login_status = False


if __name__ == '__main__':
    asyncio.run(main())
