import asyncio
import time
from functools import wraps

def async_decorator(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start_time = time.time()
        result = await func(*args, **kwargs)
        end_time = time.time()
        print(f"Function {func.__name__} executed in {end_time - start_time} seconds")
        return result
    return wrapper

@async_decorator
async def fetch_data(url):
    await asyncio.sleep(2)
    return f"Data from {url}"

@async_decorator
async def fetch_user_data(url):
    await asyncio.sleep(3)
    return f"User data from {url}"

@async_decorator
async def fetch_product_data(url):
    await asyncio.sleep(1)
    return f"Product data from {url}"

async def main():
    url = "https://example.com"
    tasks = [
        fetch_data(url),
        fetch_user_data(url),
        fetch_product_data(url)
    ]
    results = await asyncio.gather(*tasks)
    for result in results:
        print(result)

asyncio.run(main())

class AsyncContextManager:
    def __init__(self):
        self.file = None

    async def __aenter__(self):
        self.file = open("example.txt", "w")
        await asyncio.sleep(1)
        return self.file

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        self.file.close()
        await asyncio.sleep(1)

async def write_to_file():
    async with AsyncContextManager() as file:
        file.write("Hello, world!")
        await asyncio.sleep(1)

asyncio.run(write_to_file())

def sync_to_async(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        loop = asyncio.get_running_loop()
        result = await loop.run_in_executor(None, func, *args, **kwargs)
        return result
    return wrapper

def long_running_task(n):
    time.sleep(n)
    return n

@sync_to_async
def long_running_task_async(n):
    return long_running_task(n)

async def test():
    result = await long_running_task_async(2)
    print(result)

asyncio.run(test())