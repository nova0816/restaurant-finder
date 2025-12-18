import { Restaurant } from '@/types';

interface RestaurantCardProps {
  restaurant: Restaurant;
}

export default function RestaurantCard({ restaurant }: RestaurantCardProps) {
  const {
    name,
    rating,
    userRatingsTotal,
    priceLevel,
    address,
    distance,
    photoUrl,
    isOpen,
    aiExplanation,
    googleMapsUrl,
  } = restaurant;

  const getPriceDisplay = (level?: number) => {
    if (!level) return 'N/A';
    return '$'.repeat(level);
  };

  const getDistanceDisplay = (dist?: number) => {
    if (!dist) return '';
    return dist < 1 ? `${Math.round(dist * 1000)}m` : `${dist.toFixed(1)}km`;
  };

  return (
    <div className="bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow overflow-hidden">
      <div className="flex flex-col md:flex-row">
        {/* Image Section */}
        {photoUrl && (
          <div className="md:w-48 h-48 md:h-auto flex-shrink-0">
            <img
              src={photoUrl}
              alt={name}
              className="w-full h-full object-cover"
            />
          </div>
        )}

        {/* Content Section */}
        <div className="flex-1 p-4">
          <div className="flex justify-between items-start mb-2">
            <h3 className="text-xl font-semibold text-gray-900">{name}</h3>
            {isOpen !== undefined && (
              <span
                className={`text-xs px-2 py-1 rounded ${
                  isOpen
                    ? 'bg-green-100 text-green-800'
                    : 'bg-red-100 text-red-800'
                }`}
              >
                {isOpen ? 'Open' : 'Closed'}
              </span>
            )}
          </div>

          {/* Rating and Price */}
          <div className="flex items-center gap-4 mb-2">
            <div className="flex items-center">
              <span className="text-yellow-500 mr-1">⭐</span>
              <span className="font-medium text-gray-900">{rating.toFixed(1)}</span>
              <span className="text-gray-500 text-sm ml-1">
                ({userRatingsTotal} reviews)
              </span>
            </div>
            {priceLevel && (
              <span className="text-gray-600 font-medium">
                {getPriceDisplay(priceLevel)}
              </span>
            )}
            {distance && (
              <span className="text-gray-500 text-sm">
                {getDistanceDisplay(distance)}
              </span>
            )}
          </div>

          {/* Address */}
          <p className="text-gray-600 text-sm mb-3">📍 {address}</p>

          {/* AI Explanation */}
          {aiExplanation && (
            <div className="bg-blue-50 border-l-4 border-blue-400 p-3 mb-3">
              <p className="text-sm text-gray-700">
                <span className="font-medium text-blue-900">Why this matches: </span>
                {aiExplanation}
              </p>
            </div>
          )}

          {/* Action Button */}
          <a
            href={googleMapsUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-block px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium rounded transition"
          >
            View on Google Maps
          </a>
        </div>
      </div>
    </div>
  );
}
