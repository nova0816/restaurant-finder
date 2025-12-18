import json
import logging
from typing import Optional
from anthropic import Anthropic
from openai import OpenAI

from ..models.schemas import ParsedPreferences
from ..config import settings

logger = logging.getLogger(__name__)


class AIParser:
    """Parse natural language restaurant preferences using AI"""

    def __init__(self):
        self.anthropic_client = None
        self.openai_client = None

        # Initialize available clients
        if settings.anthropic_api_key:
            self.anthropic_client = Anthropic(api_key=settings.anthropic_api_key)
            logger.info("Initialized Anthropic client")
        elif settings.openai_api_key:
            self.openai_client = OpenAI(api_key=settings.openai_api_key)
            logger.info("Initialized OpenAI client")
        else:
            logger.warning("No AI API key configured, using fallback parser")

    def parse_preferences(self, preferences_text: str) -> ParsedPreferences:
        """
        Parse natural language preferences into structured data

        Args:
            preferences_text: User's natural language description

        Returns:
            ParsedPreferences object
        """
        try:
            if self.anthropic_client:
                return self._parse_with_anthropic(preferences_text)
            elif self.openai_client:
                return self._parse_with_openai(preferences_text)
            else:
                return self._fallback_parse(preferences_text)
        except Exception as e:
            logger.error(f"Error parsing preferences: {e}")
            return self._fallback_parse(preferences_text)

    def _parse_with_anthropic(self, preferences_text: str) -> ParsedPreferences:
        """Parse using Anthropic Claude API"""
        prompt = f"""Parse the following restaurant preferences into structured data. Extract:
- cuisine: type of food (e.g., "Italian", "Thai", "Mexican")
- price_level: 1 (cheap), 2 (moderate), 3 (pricey), 4 (expensive)
- keywords: list of important keywords (e.g., ["spicy", "authentic", "cozy"])
- dietary_restrictions: list (e.g., ["vegetarian", "vegan", "gluten-free", "halal"])
- ambiance: description (e.g., "romantic", "casual", "fine dining")
- party_size: if mentioned (e.g., "group", "couple", "solo", "family")
- special_requirements: list (e.g., ["outdoor seating", "WiFi", "parking"])

User preferences: "{preferences_text}"

Return ONLY a valid JSON object with these fields. Use null for missing values.
Example: {{"cuisine": "Thai", "price_level": 2, "keywords": ["spicy", "authentic"], "dietary_restrictions": [], "ambiance": "casual", "party_size": "group", "special_requirements": []}}"""

        response = self.anthropic_client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )

        # Extract JSON from response
        content = response.content[0].text.strip()

        # Try to find JSON in the response
        if content.startswith("```"):
            # Remove markdown code blocks
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]

        content = content.strip()
        parsed_data = json.loads(content)

        return ParsedPreferences(**parsed_data)

    def _parse_with_openai(self, preferences_text: str) -> ParsedPreferences:
        """Parse using OpenAI API"""
        prompt = f"""Parse the following restaurant preferences into structured JSON data. Extract:
- cuisine: type of food
- price_level: 1-4 (1=cheap, 4=expensive)
- keywords: list of important keywords
- dietary_restrictions: list
- ambiance: description
- party_size: if mentioned
- special_requirements: list

User preferences: "{preferences_text}"

Return ONLY valid JSON."""

        response = self.openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that extracts structured data from text. Always respond with valid JSON only."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        content = response.choices[0].message.content.strip()

        # Remove markdown if present
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]

        content = content.strip()
        parsed_data = json.loads(content)

        return ParsedPreferences(**parsed_data)

    def _fallback_parse(self, preferences_text: str) -> ParsedPreferences:
        """Simple keyword-based parsing as fallback"""
        text_lower = preferences_text.lower()
        keywords = []

        # Extract basic keywords
        common_cuisines = ["italian", "chinese", "japanese", "thai", "mexican", "indian",
                          "french", "american", "mediterranean", "korean", "vietnamese"]
        cuisine = None
        for c in common_cuisines:
            if c in text_lower:
                cuisine = c.title()
                break

        # Price level
        price_level = None
        if any(word in text_lower for word in ["cheap", "budget", "affordable", "inexpensive"]):
            price_level = 1
        elif any(word in text_lower for word in ["expensive", "upscale", "fine dining", "luxury"]):
            price_level = 4
        elif "moderate" in text_lower:
            price_level = 2

        # Keywords
        keyword_map = {
            "spicy": "spicy",
            "authentic": "authentic",
            "cozy": "cozy",
            "romantic": "romantic",
            "casual": "casual",
            "family": "family-friendly",
            "group": "good for groups",
            "outdoor": "outdoor seating",
            "wifi": "WiFi",
            "parking": "parking"
        }

        for key, value in keyword_map.items():
            if key in text_lower:
                keywords.append(value)

        # Dietary restrictions
        dietary = []
        if "vegetarian" in text_lower:
            dietary.append("vegetarian")
        if "vegan" in text_lower:
            dietary.append("vegan")
        if "gluten" in text_lower or "gluten-free" in text_lower:
            dietary.append("gluten-free")
        if "halal" in text_lower:
            dietary.append("halal")

        return ParsedPreferences(
            cuisine=cuisine,
            price_level=price_level,
            keywords=keywords,
            dietary_restrictions=dietary
        )

    def generate_explanation(self, restaurant_name: str, preferences: ParsedPreferences,
                            restaurant_data: dict) -> str:
        """
        Generate AI explanation for why a restaurant matches preferences

        Args:
            restaurant_name: Name of the restaurant
            preferences: Parsed user preferences
            restaurant_data: Restaurant data from Google Places

        Returns:
            Explanation string
        """
        try:
            if not (self.anthropic_client or self.openai_client):
                return self._fallback_explanation(restaurant_name, preferences)

            prompt = f"""Explain in 1-2 sentences why "{restaurant_name}" matches these preferences:
Cuisine: {preferences.cuisine or 'any'}
Price level: {preferences.price_level or 'any'}
Keywords: {', '.join(preferences.keywords) if preferences.keywords else 'none'}
Dietary: {', '.join(preferences.dietary_restrictions) if preferences.dietary_restrictions else 'none'}

Restaurant info:
- Rating: {restaurant_data.get('rating', 'N/A')}
- Price level: {restaurant_data.get('price_level', 'N/A')}
- Types: {', '.join(restaurant_data.get('types', [])[:3])}

Be concise and specific."""

            if self.anthropic_client:
                response = self.anthropic_client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=256,
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.content[0].text.strip()

            elif self.openai_client:
                response = self.openai_client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=256,
                    temperature=0.7
                )
                return response.choices[0].message.content.strip()

        except Exception as e:
            logger.error(f"Error generating explanation: {e}")
            return self._fallback_explanation(restaurant_name, preferences)

    def _fallback_explanation(self, restaurant_name: str, preferences: ParsedPreferences) -> str:
        """Generate simple explanation without AI"""
        parts = []
        if preferences.cuisine:
            parts.append(f"serves {preferences.cuisine} cuisine")
        if preferences.price_level:
            price_desc = {1: "budget-friendly", 2: "moderately priced",
                         3: "upscale", 4: "fine dining"}
            parts.append(f"is {price_desc.get(preferences.price_level, 'well-priced')}")
        if preferences.keywords:
            parts.append(f"known for being {', '.join(preferences.keywords[:2])}")

        if parts:
            return f"{restaurant_name} {' and '.join(parts)}."
        return f"{restaurant_name} matches your search criteria."


# Singleton instance
ai_parser = AIParser()
