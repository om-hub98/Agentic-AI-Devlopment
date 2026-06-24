import asyncio

async def fetch_data(task_id):
    print(f"Fetching data for task {task_id} asynchronously...")
    await asyncio.sleep(6)  # Non-blocking delay
    return {"data": "Asynchronous data", "task_id": task_id}

async def main():
    print("Starting the main function...")
    ''' This is the sequential approach, which will take longer to complete
    result1 = await fetch_data(1)
    print(result1)
    result2 = await fetch_data(2)
    print(result2)
    result3 = await fetch_data(3)
    print(result3)
    result4 = await fetch_data(4)
    print(result4) 
    '''

    start_time = asyncio.get_event_loop().time()
    result = await asyncio.gather(
        fetch_data(1),
        fetch_data(2),
        fetch_data(3),
        fetch_data(4)
    )
    print(result)
    end_time = asyncio.get_event_loop().time()
    print(f"Total time taken: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())