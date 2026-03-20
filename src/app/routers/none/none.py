from fastapi import APIRouter  # , Depends


none_router = APIRouter(prefix="/police", tags=["Police"],
                        # dependencies=[Depends(get_current_user_and_update_last_seen)]
                        # response_model = None
                        )


@none_router.get("/", response_model=dict[str, str])
async def root():
    return {"police": "There is no police now"}
