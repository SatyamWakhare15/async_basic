'''import asyncio

async def task():
    print("Task started")
    await asyncio.sleep(3)
    print("Task finished")

async def main():
    asyncio.create_task(task())
    print("Other work happening")

asyncio.run(main())
    '''

    #import asyncio py's inbuilt lib.
import asyncio

async def download_file():
    print("Download started...")
    await asyncio.sleep(3) # await -> pause here without blocking 
                           # asyncio.sleep -> pretend to download for 3 seconds
    print("Download finished !")# runs after 3 seconds wait is over

async def read_messages():
    print("Reading messages..")
    await asyncio.sleep(1) # wait 1 sec without blocking ,other tasks can run during this time
    print("Done reading messages")

async def main():
    task1 = asyncio.create_task(download_file())
    task2 = asyncio.create_task(read_messages())

    await task1
    await task2

asyncio.run(main())
#Starts the async event loop
#Runs the main() function properly.