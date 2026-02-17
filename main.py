from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import math

import crud, models, schemas
from database import engine, get_db
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# Rate limiter setup
limiter = Limiter(key_func=get_remote_address)
app = FastAPI(
    title="GochangFast API",
    description="FastAPI port of GochangBoot API (Read-only)",
    version="1.1.0"
)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 실운영시에는 특정 도메인으로 제한 권장
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)

def get_pagination(total_elements: int, skip: int, limit: int):
    current_page = skip // limit
    total_pages = math.ceil(total_elements / limit)
    return schemas.Pagination(
        total_pages=total_pages,
        total_elements=total_elements,
        current_page=current_page,
        current_elements=limit # 실제 반환된 개수로 정밀하게 할 수도 있음
    )

@app.get("/api/contents/search", response_model=schemas.Header[List[schemas.ContentResponse]])
@limiter.limit("100/minute")
def search_contents(
    request: Request,
    searchType: str = "TITLE",
    searchWord: str = "",
    page: int = 0,
    size: int = 15,
    db: Session = Depends(get_db)
):
    skip = page * size
    items, total = crud.search_contents(db, searchType, searchWord, skip, size)
    
    data = [
        schemas.ContentResponse(
            id=item.id,
            number=item.number,
            title=item.title,
            write_date=item.writedate,
            writer=item.writer,
            count=item.count,
            recommend=item.recommend,
            reply_count=item.replycount,
            content=item.content,
            picture=item.picture
        ) for item in items
    ]
    
    pagination = get_pagination(total, skip, size)
    return schemas.Header.ok(data=data, pagination=pagination)

@app.get("/api/contents/{id}/title", response_model=schemas.Header[str])
def get_content_title(id: int, db: Session = Depends(get_db)):
    content = crud.get_content(db, id)
    if not content:
        return schemas.Header.ok(data="게시물 없음")
    return schemas.Header.ok(data=content.title)

@app.get("/api/replies/byContent/{contentId}", response_model=schemas.Header[List[schemas.ReplyResponse]])
@limiter.limit("100/minute")
def read_replies(
    request: Request,
    contentId: int,
    page: int = 0,
    size: int = 15,
    db: Session = Depends(get_db)
):
    skip = page * size
    items, total = crud.get_replies_by_content_id(db, contentId, skip, size)
    
    data = [
        schemas.ReplyResponse(
            id=item.id,
            write_date=item.writedate,
            writer=item.writer,
            content=item.content,
            is_re_reply=item.isrereply,
            index_in_content=item.indexincontent,
            content_id=item.contentid
        ) for item in items
    ]
    
    pagination = get_pagination(total, skip, size)
    return schemas.Header.ok(data=data, pagination=pagination)

@app.get("/")
def root():
    return {"message": "GochangFast API is running. (Read-only)"}
