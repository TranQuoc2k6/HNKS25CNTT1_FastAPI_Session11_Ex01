from fastapi import FastAPI,HTTPException,status,Depends,Request,Path
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from database import *
from models import *
from schema import *
from user_service import *
from datetime import datetime
from fastapi.encoders import jsonable_encoder
app = FastAPI()

Base.metadata.create_all(bind = engine)

def get_db():
    db = LocalSession()
    try:
       yield db
    finally:
        db.close()


def create_response(
        status_code:int,
        message:str,
        error = None,
        data = None,
        path = ""
):
    return JSONResponse(
        status_code=status_code,
        content={
            "status_code":status_code,
            "message": message,
            "error":error,
            "data":data,
            "timestamp": datetime.isoformat(),
            "path":path
        }
    )

@app.exception_handler(RequestValidationError)

def request_validation_handler(request:Request,exc:RequestValidationError):
    return create_response(
        status_code=422,
        message="Dinh dang du lieu khong dung",
        error=exc.errors,
        path=request.url.path
    )
@app.exception_handler(HTTPException)

def http_exception_handler(request:Request,exc:HTTPException):
    return create_response(
        status_code=exc.status_code,
        message=exc.detail,
        path=request.url.path
    )

@app.exception_handler(Exception)

def exception_handler(request:Request,exc:Exception):
    print(f"[INTERNAL SERVER ERROR] Path: {request.url.path} {str(exc)}")
    return create_response(
        status_code=500,
        message="Server gap su co, vui long thu lai sau",
        path = request.url.path
    )
@app.get("/parking-slots",response_model=list[Response],tags=["Lấy danh sách toàn bộ vị trí đỗ xe"])
def show_all_parking(request:Request,db:Session = Depends(get_db)):
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Thanh cong lay toan bo du lieu",
        data= jsonable_encoder(show_all(db)),
        path= request.url.path
    )

@app.post("/parking-slots",response_model=Response,tags = ["Thêm vị trí đỗ xe mới"])
def new_parking_slot(request:Request,new_slot:CreateSlot,db:Session = Depends(get_db)):
    check = add_slot(new_slot,db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ma vi tri do da ton tai"
        )
    return create_response(
        status_code=status.HTTP_201_CREATED,
        message="Khoi tao thanh cong vi tri do xe moi",
        data=jsonable_encoder(check),
        path=request.url.path
    )

@app.get("/parking-slots/{slot_id}",response_model=Response,tags = ["Lấy thông tin chi tiết một vị trí đỗ xe"])

def show_information_through_id(request:Request,slot_id:int = Path(...),db:Session = Depends(get_db)):
    check = show_through_id(slot_id,db)
    if check is None:
        return create_response(
            status_code=status.HTTP_404_NOT_FOUND,
            message="Parking slot not found",
            error="Not Found",
            path=request.url.path
        )
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Tim thay vi tri do xe",
        data = jsonable_encoder(check),
        path=request.url.path
    )