export interface SearchRequest {
  location: string;
  preferences: string;
}

export interface Restaurant {
  id: string;
  name: string;
  rating: number;
  userRatingsTotal: number;
  priceLevel?: number;
  address: string;
  distance?: number;
  photoUrl?: string;
  isOpen?: boolean;
  aiExplanation?: string;
  googleMapsUrl: string;
}

export interface SearchResponse {
  restaurants: Restaurant[];
  message?: string;
}
