from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models import User, Project
from schemas import ProjectCreate, ProjectUpdate, ProjectResponse
from dependencies import get_current_user
from uuid import UUID
from datetime import datetime
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

async def get_or_create_user(db: AsyncSession, firebase_user: dict) -> User:
    """Get or create a user from Firebase UID"""
    stmt = select(User).where(User.firebase_uid == firebase_user["uid"])
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if not user:
        user = User(
            firebase_uid=firebase_user["uid"],
            email=firebase_user.get("email", "no-email@temp.com"),
            name=firebase_user.get("name", "Designer")
        )
        db.add(user)
        await db.commit()
        await db.refresh(user)
        logger.info(f"Created new user: {user.id} - {user.email}")
    
    return user

@router.get("/", response_model=list[ProjectResponse])
async def list_projects(
    db: AsyncSession = Depends(get_db),
    firebase_user: dict = Depends(get_current_user)
):
    """List all projects for the authenticated user"""
    user = await get_or_create_user(db, firebase_user)
    
    stmt = select(Project).where(Project.user_id == user.id).order_by(Project.updated_at.desc())
    result = await db.execute(stmt)
    projects = result.scalars().all()
    
    return projects

@router.post("/", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(
    data: ProjectCreate,
    db: AsyncSession = Depends(get_db),
    firebase_user: dict = Depends(get_current_user)
):
    """Create a new project with empty canvas"""
    user = await get_or_create_user(db, firebase_user)
    
    project = Project(
        user_id=user.id,
        title=data.title,
        canvas_state={"layers": []},
    )
    
    db.add(project)
    await db.commit()
    await db.refresh(project)
    
    logger.info(f"Created project: {project.id} for user: {user.id}")
    return project

@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(
    project_id: UUID,
    db: AsyncSession = Depends(get_db),
    firebase_user: dict = Depends(get_current_user)
):
    """Get a single project by ID"""
    user = await get_or_create_user(db, firebase_user)
    
    stmt = select(Project).where(Project.id == project_id, Project.user_id == user.id)
    result = await db.execute(stmt)
    project = result.scalar_one_or_none()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found or you don't have access"
        )
    
    return project

@router.patch("/{project_id}", response_model=ProjectResponse)
async def update_project(
    project_id: UUID,
    data: ProjectUpdate,
    db: AsyncSession = Depends(get_db),
    firebase_user: dict = Depends(get_current_user)
):
    """Update a project (title, thumbnail, canvas_state)"""
    user = await get_or_create_user(db, firebase_user)
    
    stmt = select(Project).where(Project.id == project_id, Project.user_id == user.id)
    result = await db.execute(stmt)
    project = result.scalar_one_or_none()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found or you don't have access"
        )
    
    # Update fields
    if data.title is not None:
        project.title = data.title
    
    if data.thumbnail is not None:
        project.thumbnail = data.thumbnail
    
    if data.canvas_state is not None:
        # Ensure we have a valid structure
        canvas_dict = data.canvas_state.model_dump()
        project.canvas_state = canvas_dict
    
    project.updated_at = datetime.utcnow()
    
    await db.commit()
    await db.refresh(project)
    
    logger.info(f"Updated project: {project.id}")
    return project

@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(
    project_id: UUID,
    db: AsyncSession = Depends(get_db),
    firebase_user: dict = Depends(get_current_user)
):
    """Delete a project"""
    user = await get_or_create_user(db, firebase_user)
    
    stmt = select(Project).where(Project.id == project_id, Project.user_id == user.id)
    result = await db.execute(stmt)
    project = result.scalar_one_or_none()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found or you don't have access"
        )
    
    await db.delete(project)
    await db.commit()
    
    logger.info(f"Deleted project: {project.id}")
    return None