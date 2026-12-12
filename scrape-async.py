import asyncio
import aiohttp
from bs4 import BeautifulSoup
async def fetch(session, url):
    async with session.get(url) as res:
        return BeautifulSoup(await res.text(), "html.parser")
async def main(urls):
    async with aiohttp.ClientSession() as s:
        return await asyncio.gather(*(fetch(s, u) for u in urls))
