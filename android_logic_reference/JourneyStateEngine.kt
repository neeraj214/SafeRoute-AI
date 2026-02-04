enum class JourneyState {
    IDLE,
    TRAVELING_TO_B,
    ARRIVED_AT_B,
    TRAVELING_TO_A,
    ARRIVED_AT_A
}

object JourneyStateEngine {
    private var currentState = JourneyState.IDLE
    
    // Geofence Radius in meters
    private const val GEOFENCE_RADIUS = 100.0 
    
    // Speed threshold in m/s (approx 5 km/h)
    private const val MOVING_THRESHOLD = 1.4 

    fun updateState(
        currentLat: Double, currentLon: Double, currentSpeed: Float,
        startLat: Double, startLon: Double,
        endLat: Double, endLon: Double
    ): JourneyState {
        
        val distToStart = calculateDistance(currentLat, currentLon, startLat, startLon)
        val distToEnd = calculateDistance(currentLat, currentLon, endLat, endLon)

        when (currentState) {
            JourneyState.IDLE -> {
                // If moving away from Start A -> TRAVELING_TO_B
                if (distToStart > GEOFENCE_RADIUS && currentSpeed > MOVING_THRESHOLD) {
                    currentState = JourneyState.TRAVELING_TO_B
                }
            }
            JourneyState.TRAVELING_TO_B -> {
                // If inside End B Geofence -> ARRIVED_AT_B
                if (distToEnd < GEOFENCE_RADIUS) {
                    currentState = JourneyState.ARRIVED_AT_B
                }
            }
            JourneyState.ARRIVED_AT_B -> {
                // If leaving End B -> TRAVELING_TO_A
                if (distToEnd > GEOFENCE_RADIUS && currentSpeed > MOVING_THRESHOLD) {
                    currentState = JourneyState.TRAVELING_TO_A
                }
            }
            JourneyState.TRAVELING_TO_A -> {
                // If inside Start A Geofence -> ARRIVED_AT_A
                if (distToStart < GEOFENCE_RADIUS) {
                    currentState = JourneyState.ARRIVED_AT_A
                }
            }
            JourneyState.ARRIVED_AT_A -> {
                 // Reset or wait for next departure
                 currentState = JourneyState.IDLE
            }
        }
        return currentState
    }

    private fun calculateDistance(lat1: Double, lon1: Double, lat2: Double, lon2: Double): Float {
        val results = FloatArray(1)
        android.location.Location.distanceBetween(lat1, lon1, lat2, lon2, results)
        return results[0]
    }
}
