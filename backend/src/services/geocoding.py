import logging
from typing import Tuple, Optional
import googlemaps
from ..config import settings

logger = logging.getLogger(__name__)


class GeocodingService:
    """Convert location text to coordinates using Google Geocoding API"""

    def __init__(self):
        self.client = googlemaps.Client(key=settings.google_maps_api_key)

    def geocode_location(self, location: str) -> Optional[Tuple[float, float]]:
        """
        Convert location text to (latitude, longitude) coordinates

        Args:
            location: Address, landmark, or place name

        Returns:
            Tuple of (latitude, longitude) or None if not found
        """
        try:
            # Check if it's already coordinates (lat, lng format)
            if self._is_coordinates(location):
                return self._parse_coordinates(location)

            # Use Google Geocoding API
            geocode_result = self.client.geocode(location)

            if not geocode_result:
                logger.warning(f"No geocoding results for location: {location}")
                return None

            # Extract coordinates from first result
            geometry = geocode_result[0]['geometry']['location']
            lat = geometry['lat']
            lng = geometry['lng']

            logger.info(f"Geocoded '{location}' to ({lat}, {lng})")
            return (lat, lng)

        except Exception as e:
            logger.error(f"Error geocoding location '{location}': {e}")
            return None

    def _is_coordinates(self, location: str) -> bool:
        """Check if location string is already in coordinate format"""
        try:
            parts = location.replace(' ', '').split(',')
            if len(parts) == 2:
                lat = float(parts[0])
                lng = float(parts[1])
                return -90 <= lat <= 90 and -180 <= lng <= 180
        except (ValueError, IndexError):
            pass
        return False

    def _parse_coordinates(self, location: str) -> Tuple[float, float]:
        """Parse coordinate string to tuple"""
        parts = location.replace(' ', '').split(',')
        return (float(parts[0]), float(parts[1]))

    def get_formatted_address(self, location: str) -> Optional[str]:
        """
        Get formatted address for a location

        Args:
            location: Address or place name

        Returns:
            Formatted address string or None
        """
        try:
            geocode_result = self.client.geocode(location)
            if geocode_result:
                return geocode_result[0]['formatted_address']
        except Exception as e:
            logger.error(f"Error getting formatted address: {e}")
        return None


# Singleton instance
geocoding_service = GeocodingService()
