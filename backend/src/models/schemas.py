from pydantic import BaseModel, Field
from typing import Optional, List


class SearchRequest(BaseModel):
    """Request model for restaurant search"""
    location: str = Field(..., description="Location to search (address, landmark, or coordinates)")
    preferences: str = Field(..., description="Natural language description of restaurant preferences")


class ParsedPreferences(BaseModel):
    """AI-parsed user preferences"""
    cuisine: Optional[str] = None
    price_level: Optional[int] = Field(None, ge=1, le=4, description="1=cheap, 4=expensive")
    keywords: List[str] = Field(default_factory=list)
    dietary_restrictions: List[str] = Field(default_factory=list)
    ambiance: Optional[str] = None
    party_size: Optional[str] = None
    special_requirements: List[str] = Field(default_factory=list)


class Restaurant(BaseModel):
    """Restaurant information from Google Places"""
    id: str = Field(..., description="Google Place ID")
    name: str
    rating: float
    user_ratings_total: int = Field(..., alias="userRatingsTotal")
    price_level: Optional[int] = Field(None, alias="priceLevel")
    address: str
    distance: Optional[float] = None
    photo_url: Optional[str] = Field(None, alias="photoUrl")
    is_open: Optional[bool] = Field(None, alias="isOpen")
    ai_explanation: Optional[str] = Field(None, alias="aiExplanation")
    google_maps_url: str = Field(..., alias="googleMapsUrl")

    class Config:
        populate_by_name = True


class SearchResponse(BaseModel):
    """Response model for restaurant search"""
    restaurants: List[Restaurant]
    message: Optional[str] = None
