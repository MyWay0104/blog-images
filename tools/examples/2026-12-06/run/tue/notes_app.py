from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route

NOTES = [
    {"title": "달리기를 다룬 에세이"},
    {"title": "파이썬 입문서"},
]


async def notes(request):
    return JSONResponse(NOTES)


app = Starlette(routes=[Route("/notes", notes)])
