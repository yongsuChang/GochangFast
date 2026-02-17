from sqlalchemy.orm import Session
from sqlalchemy import or_
import models

def get_content(db: Session, content_id: int):
    return db.query(models.Content).filter(models.Content.id == content_id, models.Content.is_deleted == False).first()

def search_contents(db: Session, search_type: str, search_word: str, skip: int = 0, limit: int = 15):
    query = db.query(models.Content).filter(models.Content.is_deleted == False)
    
    if search_word:
        if search_type == "TITLE":
            query = query.filter(models.Content.title.contains(search_word))
        elif search_type == "CONTENT":
            query = query.filter(models.Content.content.contains(search_word))
        elif search_type == "WRITER":
            query = query.filter(models.Content.writer.contains(search_word))
        else:
            # Default to TITLE search if type is unknown or TITLE
            query = query.filter(models.Content.title.contains(search_word))
            
    total_elements = query.count()
    items = query.order_by(models.Content.id.desc()).offset(skip).limit(limit).all()
    
    return items, total_elements

def get_replies_by_content_id(db: Session, content_id: int, skip: int = 0, limit: int = 15):
    # Content의 id로 number를 찾아서 Reply의 contentid와 매칭 (GochangBoot 로직 준수)
    content = db.query(models.Content).filter(models.Content.id == content_id).first()
    if not content:
        return [], 0
    
    try:
        content_number = int(content.number)
    except (ValueError, TypeError):
        content_number = 0
        
    query = db.query(models.Reply).filter(models.Reply.contentid == content_number)
    total_elements = query.count()
    items = query.order_by(models.Reply.indexincontent.asc()).offset(skip).limit(limit).all()
    
    return items, total_elements
