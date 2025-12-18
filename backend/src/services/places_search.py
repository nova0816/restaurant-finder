import logging
from typing import List, Tuple, Optional
import googlemaps
from math import radians, cos, sin, asin, sqrt

from ..models.schemas import Restaurant, ParsedPreferences
from ..config import settings

logger = logging.getLogger(__name__)


class PlacesSearchService:
    """Search for restaurants using Google Places API"""

    def __init__(self):
        self.client = googlemaps.Client(key=settings.google_maps_api_key)

    def search_restaurants(
        self,
        coordinates: Tuple[float, float],
        preferences: ParsedPreferences,
        radius: int = None
    ) -> List[dict]:
        """
        Search for restaurants near coordinates matching preferences

        Args:
            coordinates: (latitude, longitude) tuple
            preferences: Parsed user preferences
            radius: Search radius in meters (default from settings)

        Returns:
            List of restaurant data from Google Places
        """
        radius = radius or settings.default_search_radius
        lat, lng = coordinates

        try:
            # Build search query
            query_parts = []
            if preferences.cuisine:
                query_parts.append(preferences.cuisine)
            if preferences.keywords:
                query_parts.extend(preferences.keywords[:2])  # Limit keywords

            query = " ".join(query_parts) if query_parts else "restaurant"

            logger.info(f"Searching for '{query}' near ({lat}, {lng}) within {radius}m")

            # Perform nearby search
            places_result = self.client.places_nearby(
                location=(lat, lng),
                radius=radius,
                type='restaurant',
                keyword=query
            )

            results = places_result.get('results', [])

            # Filter by rating
            results = [r for r in results if r.get('rating', 0) >= settings.min_rating]

            # Filter by price level if specified
            if preferences.price_level:
                # Allow +/- 1 price level flexibility
                results = [
                    r for r in results
                    if not r.get('price_level') or
                    abs(r.get('price_level', 0) - preferences.price_level) <= 1
                ]

            # Sort by rating and number of reviews
            results.sort(
                key=lambda x: (x.get('rating', 0) * 100 + min(x.get('user_ratings_total', 0), 1000)),
                reverse=True
            )

            # Limit results
            results = results[:settings.max_results]

            # Add distance to each result
            for result in results:
                result_lat = result['geometry']['location']['lat']
                result_lng = result['geometry']['location']['lng']
                result['distance'] = self._calculate_distance(lat, lng, result_lat, result_lng)

            logger.info(f"Found {len(results)} restaurants")
            return results

        except Exception as e:
            logger.error(f"Error searching places: {e}")
            return []

    def get_place_details(self, place_id: str) -> Optional[dict]:
        """
        Get detailed information about a place

        Args:
            place_id: Google Place ID

        Returns:
            Place details or None
        """
        try:
            result = self.client.place(
                place_id,
                fields=[
                    'name', 'rating', 'user_ratings_total', 'price_level',
                    'formatted_address', 'geometry', 'photos', 'opening_hours',
                    'types', 'url'
                ]
            )
            return result.get('result')
        except Exception as e:
            logger.error(f"Error getting place details: {e}")
            return None

    def get_photo_url(self, photo_reference: str, max_width: int = 400) -> str:
        """
        Get photo URL from photo reference

        Args:
            photo_reference: Google Places photo reference
            max_width: Maximum width of photo

        Returns:
            Photo URL
        """
        return (
            f"https://maps.googleapis.com/maps/api/place/photo"
            f"?maxwidth={max_width}"
            f"&photoreference={photo_reference}"
            f"&key={settings.google_maps_api_key}"
        )

    def convert_to_restaurant_model(self, place_data: dict) -> Restaurant:
        """
        Convert Google Places data to Restaurant model

        Args:
            place_data: Raw place data from Google Places API

        Returns:
            Restaurant model instance
        """
        place_id = place_data['place_id']

        # Get photo URL
        photo_url = None
        if place_data.get('photos'):
            photo_reference = place_data['photos'][0]['photo_reference']
            photo_url = self.get_photo_url(photo_reference)

        # Check if open
        is_open = None
        if place_data.get('opening_hours'):
            is_open = place_data['opening_hours'].get('open_now')

        # Build Google Maps URL
        google_maps_url = f"https://www.google.com/maps/place/?q=place_id:{place_id}"

        return Restaurant(
            id=place_id,
            name=place_data['name'],
            rating=place_data.get('rating', 0.0),
            userRatingsTotal=place_data.get('user_ratings_total', 0),
            priceLevel=place_data.get('price_level'),
            address=place_data.get('vicinity', place_data.get('formatted_address', 'Address not available')),
            distance=place_data.get('distance'),
            photoUrl=photo_url,
            isOpen=is_open,
            googleMapsUrl=google_maps_url
        )

    def _calculate_distance(self, lat1: float, lng1: float, lat2: float, lng2: float) -> float:
        """
        Calculate distance between two coordinates using Haversine formula

        Args:
            lat1, lng1: First coordinate
            lat2, lng2: Second coordinate

        Returns:
            Distance in kilometers
        """
        # Convert to radians
        lat1, lng1, lat2, lng2 = map(radians, [lat1, lng1, lat2, lng2])

        # Haversine formula
        dlng = lng2 - lng1
        dlat = lat2 - lat1
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlng/2)**2
        c = 2 * asin(sqrt(a))

        # Radius of earth in kilometers
        r = 6371

        return round(c * r, 2)


# Singleton instance
places_search_service = PlacesSearchService()
