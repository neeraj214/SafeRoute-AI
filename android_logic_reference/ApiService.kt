import retrofit2.Call
import retrofit2.http.Body
import retrofit2.http.POST

interface ApiService {
    @POST("journey/update")
    fun updateLocation(@Body update: LocationUpdate): Call<JourneyResponse>
    
    @POST("journey/start")
    fun startJourney(@Body journey: JourneyStartRequest): Call<JourneyLog>
}

data class LocationUpdate(
    val lat: Double,
    val lon: Double,
    val speed: Float,
    val timestamp: String,
    val journey_id: Int
)

data class JourneyResponse(
    val status: String,
    val distance_remaining_km: Float,
    val eta_minutes: Float
)
