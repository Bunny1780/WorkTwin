import asyncio

import httpx


def request(app, method, path, **kwargs):
    """Send an HTTP request directly to the ASGI app without opening a port."""
    async def send():
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://testserver") as client:
            return await client.request(method, path, **kwargs)

    return asyncio.run(send())
