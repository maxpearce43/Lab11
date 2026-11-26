# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline:
    #   1. Define a small async helper that returns n * 2.
    #   2. Create one coroutine per number in `numbers` and run them concurrently
    #      with asyncio.gather.
    #   3. Return the resulting list in the original order.
    async def double(n):
        return n * 2

    return list(await asyncio.gather(*(double(n) for n in numbers)))


async def fastest(jobs):
    # Outline:
    #   1. Define an async helper that awaits asyncio.sleep(delay) and returns label.
    #   2. Start all jobs concurrently as tasks.
    #   3. Use asyncio.as_completed to get the first finished task's label, cancel
    #      any remaining tasks, and return the winning label.
    if not jobs:
        return None

    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    tasks = [asyncio.create_task(run_job(label, delay)) for label, delay in jobs]
    winner = None
    for completed in asyncio.as_completed(tasks):
        winner = await completed
        break

    for task in tasks:
        if not task.done():
            task.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)
    return winner


def echo_once(host, port, message):
    # Outline:
    #   1. Open a TCP socket (AF_INET, SOCK_STREAM) using a context manager.
    #   2. Connect to (host, port) and send `message` encoded as bytes.
    #   3. Receive the server's reply, decode it to a string, and return it.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        sock.sendall(message.encode())
        data = sock.recv(1024)
    return data.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
