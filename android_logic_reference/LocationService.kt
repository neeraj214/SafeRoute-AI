import android.app.Service
import android.content.Intent
import android.os.IBinder
import android.location.Location
import com.google.android.gms.location.*

class LocationService : Service() {

    private lateinit var fusedLocationClient: FusedLocationProviderClient
    private lateinit var locationCallback: LocationCallback

    override fun onCreate() {
        super.onCreate()
        fusedLocationClient = LocationServices.getFusedLocationProviderClient(this)
        
        locationCallback = object : LocationCallback() {
            override fun onLocationResult(locationResult: LocationResult) {
                for (location in locationResult.locations) {
                    processLocation(location)
                }
            }
        }
        startLocationUpdates()
    }

    private fun startLocationUpdates() {
        val locationRequest = LocationRequest.create().apply {
            interval = 10000 // 10 seconds
            fastestInterval = 5000
            priority = LocationRequest.PRIORITY_HIGH_ACCURACY
        }
        
        try {
            fusedLocationClient.requestLocationUpdates(
                locationRequest, locationCallback, null
            )
        } catch (e: SecurityException) {
            e.printStackTrace()
        }
    }

    private fun processLocation(location: Location) {
        // 1. Get current config from SharedPrefs
        // 2. Update Journey State
        // val newState = JourneyStateEngine.updateState(...)
        
        // 3. Send to Backend
        // val update = LocationUpdate(lat=location.latitude, lon=location.longitude, speed=location.speed, ...)
        // apiService.updateLocation(update)
        
        // 4. Handle Notifications if state changed
    }

    override fun onBind(intent: Intent?): IBinder? {
        return null
    }
}
