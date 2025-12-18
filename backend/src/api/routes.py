import logging
from fastapi import APIRouter, HTTPException
from typing import List

from ..models.schemas import SearchRequest, SearchResponse, Restaurant
from ..services import ai_parser, geocoding_service, places_search_service

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/api/search", response_model=SearchResponse)
async def search_restaurants(request: SearchRequest):
    """
    Search for restaurants based on location and preferences

    Args:
        request: SearchRequest with location and preferences

    Returns:
        SearchResponse with list of matching restaurants
    """
    try:
        logger.info(f"Search request: location='{request.location}', preferences='{request.preferences}'")

        # Step 1: Parse preferences using AI
        parsed_preferences = ai_parser.parse_preferences(request.preferences)
        logger.info(f"Parsed preferences: {parsed_preferences}")

        # Step 2: Geocode location
        coordinates = geocoding_service.geocode_location(request.location)
        if not coordinates:
            raise HTTPException(
                status_code=400,
                detail=f"Could not find location: {request.location}"
            )

        logger.info(f"Geocoded to coordinates: {coordinates}")

        # Step 3: Search for restaurants
        places_results = places_search_service.search_restaurants(
            coordinates,
            parsed_preferences
        )

        if not places_results:
            return SearchResponse(
                restaurants=[],
                message="No restaurants found matching your criteria. Try broadening your search."
            )

        # Step 4: Convert to Restaurant models and add AI explanations
        restaurants: List[Restaurant] = []
        for place_data in places_results:
            restaurant = places_search_service.convert_to_restaurant_model(place_data)

            # Generate AI explanation for why this restaurant matches
            try:
                explanation = ai_parser.generate_explanation(
                    restaurant.name,
                    parsed_preferences,
                    place_data
                )
                restaurant.ai_explanation = explanation
            except Exception as e:
                logger.warning(f"Could not generate explanation: {e}")
                restaurant.ai_explanation = None

            restaurants.append(restaurant)

        logger.info(f"Returning {len(restaurants)} restaurants")

        return SearchResponse(
            restaurants=restaurants,
            message=None
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing search request: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while searching for restaurants: {str(e)}"
        )


@router.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "restaurant-finder-api"}
