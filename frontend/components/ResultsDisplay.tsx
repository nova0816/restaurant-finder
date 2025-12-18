import { Restaurant } from '@/types';
import RestaurantCard from './RestaurantCard';

interface ResultsDisplayProps {
  restaurants: Restaurant[];
  message?: string;
}

export default function ResultsDisplay({ restaurants, message }: ResultsDisplayProps) {
  if (message) {
    return (
      <div className="mt-8 text-center">
        <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 inline-block">
          <p className="text-gray-700">{message}</p>
        </div>
      </div>
    );
  }

  if (restaurants.length === 0) {
    return null;
  }

  return (
    <div className="mt-8 w-full max-w-4xl mx-auto">
      <h2 className="text-2xl font-bold text-gray-900 mb-4">
        Found {restaurants.length} restaurant{restaurants.length !== 1 ? 's' : ''}
      </h2>
      <div className="space-y-4">
        {restaurants.map((restaurant) => (
          <RestaurantCard key={restaurant.id} restaurant={restaurant} />
        ))}
      </div>
    </div>
  );
}
