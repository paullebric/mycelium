# WorkManager (embarqué par Play Asset Delivery) crée sa base Room par réflexion :
# sans ces règles, R8 casse WorkDatabase_Impl et l'app plante au démarrage
# (« Failed to create an instance of class androidx.work.impl.WorkDatabase »).
-keep class androidx.work.** { *; }
-keep class * extends androidx.room.RoomDatabase { *; }
-keep class androidx.room.** { *; }
-keep class androidx.startup.** { *; }
-keep class * implements androidx.startup.Initializer { *; }
-keep class com.google.android.play.core.** { *; }
-dontwarn androidx.work.**
-dontwarn com.google.android.play.core.**
