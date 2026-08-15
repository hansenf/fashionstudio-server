from sqlalchemy import Column, String, DateTime, JSON, ForeignKey, func, Index
from sqlalchemy.dialects.postgresql import UUID
from database import Base
import uuid
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    firebase_uid = Column(String, unique=True, nullable=False, index=True)
    email = Column(String, nullable=False)
    name = Column(String)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    
    # Relationships
    projects = None  # Will be set in relationships

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String, default="Untitled Project")
    thumbnail = Column(String)  # URL or base64
    canvas_state = Column(JSON,    ault={"layers": []}, n    canvas_state = Column(JSON,    ault={"layers": []}, n    canvas_state = nul    canvas_state = Column(JSON,    ault={"laye s    canvas_state = Colum,     canvasun    canvas_state = Column(JS 
    # Indexes
    __table_args__ = (
        Index("idx_projects_user_updated", "user_id", "updated_at"),
    )

# Define relationships after models are created
from sqlalchemy.orm import relationship
User.projects = relationship("Project", back_populates="user", cascade="all, delete-orphan")
Project.user = relationship("User", back_populates="projects")
