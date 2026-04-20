from fastapi import APIRouter
from fastapi.responses import FileResponse
from pathlib import Path

files_router = APIRouter(prefix="/download", tags=["Files download"],
                         # response_model = None
                         )
global_path = Path(__file__).parent / 'files'
print(global_path)


@files_router.get("/app-debug.apk")
async def get_app_debug():
    return FileResponse(path=global_path / 'app-debug.apk', filename='app-debug.apk', media_type='application/octet-stream')
