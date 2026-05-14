from fastapi import APIRouter, Depends
# from ..dependencies import get_token_header
router = APIRouter()


class InitRouting():
    def __init__(self , prefix_url):
        self.prefix_url = prefix_url
        # return APIRouter()
        # return APIRouter(
        #     prefix="/"+ prefix_url,
        #     tags=[prefix_url],
        #     dependencies=[Depends(get_token_header)],
        #     responses={404: {"description": "Not found"}},
        # )
    def getRouter(self):
        return APIRouter(
            prefix="/"+ self.prefix_url,
            tags=[ self.prefix_url],
            # dependencies=[Depends(get_token_header)],
            responses={404: {"description": "Not found"}},
        )

