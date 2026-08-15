from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import datetime
from uuid import UUID

# Layer Schema
class LayerData(BaseModel):
    id: str
    type: str  # 'svg-template', 'generated-image', 'shape', 'text'
    data: dict = Field(default_factory=dict)
    zIndex: int = 0
    visible: bool = True
    locked: bool = False

class CanvasState(BaseModel):
    layers: List[LayerData] = Field(default_factory=list)

# Project Schemas
class ProjectCreate(BaseModel):
    title: str = "Untitled Project"

class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    canvas_state: Optional[CanvasState] = None
    thumbnail: Optional[str] = None

class ProjectResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    thumbnail: Optional[str] = None
    canvas_state: dict
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isofor            datetime: laSc            datetime: lambda v: v.:
                                        =                          t)
                   ict]              lt                   ict]   Re          eModel):
    reply: str
    actions: List[dict] = Field(default_factory=list)

# Image Generation Schemas
class GenerateImageRequest(BaseModel):
    prompt: str
    style: Optional[str] = "photorealistic, studio lighting, white background"
    width: int = 1024
    height: int = 1024

class GenerateImageResponse(BaseModel):class GenerateImageResponse(BaseM creclass GenerateImageRespod(defaulclass GenerateImageResponse(Bah class GenerateImageResponse(BaseModel):class d:class GenerateImatr
    name: Optional[str] = None
