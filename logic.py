from database import DatabaseConfig


async def registration(db: DatabaseConfig, username: str, password_hash: str):
    try:
        async with db.pool.acquire() as conn:
            await conn.execute("""
                INSERT INTO users (username, password)
                VALUES ($1, $2);
            """, username, password_hash)
        print("User registered successfully!")
    except Exception as e:
        print('Error in registration:', e)



async def login(db: DatabaseConfig, username: str, password: str):
    try:
        async with db.pool.acquire() as conn:
            user = await conn.fetchrow("""
                SELECT id FROM users
                WHERE username = $1 AND password = $2;
            """, username, password)
        return user if user else None
    except Exception as e:
        print('Error in login:', e)
        return None



async def create_task(db: DatabaseConfig, title: str, description: str, user_id: int):
    try:
        async with db.pool.acquire() as conn:
            await conn.execute("""
                INSERT INTO todos (title, description, user_id)
                VALUES ($1, $2, $3);
            """, title, description, user_id)
        print('Task added!')
    except Exception as e:
        print('Error in create_task:', e)



async def update_tasks(db: DatabaseConfig, task_id: int, title: str, description: str):
    try:
        async with db.pool.acquire() as conn:
            await conn.execute("""
                UPDATE todos
                SET title = $1, description = $2
                WHERE id = $3;
            """, title, description, task_id)
        print('Task updated!')
    except Exception as e:
        print('Error in update_task:', e)


async def get_tasks(db: DatabaseConfig, user_id: int):
    try:
        async with db.pool.acquire() as conn:
            tasks = await conn.fetch("""
                SELECT * FROM todos
                WHERE user_id = $1;
            """, user_id)
        return tasks
    except Exception as e:
        print('Error in get_tasks:', e)
        return []


async def get_task_by_id(db: DatabaseConfig, task_id: int):
    try:
        async with db.pool.acquire() as conn:
            task = await conn.fetchrow("""
                SELECT * FROM todos
                WHERE id = $1;
            """, task_id)
        return task
    except Exception as e:
        print('Error in get_task_by_id:', e)
        return None


async def delete_task(db: DatabaseConfig, task_id: int):
    try:
        async with db.pool.acquire() as conn:
            result = await conn.execute("""
                DELETE FROM todos
                WHERE id = $1;
            """, task_id)
        print('Task deleted!' if result == "DELETE 1" else 'Task not found!')
    except Exception as e:
        print('Error in delete_task:', e)
