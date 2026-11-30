package fr.mycelium.carte

import androidx.activity.result.ActivityResultLauncher
import androidx.activity.result.IntentSenderRequest
import androidx.activity.result.contract.ActivityResultContracts
import com.google.android.play.core.assetpacks.AssetPackManager
import com.google.android.play.core.assetpacks.AssetPackManagerFactory
import com.google.android.play.core.assetpacks.AssetPackState
import com.google.android.play.core.assetpacks.model.AssetPackStatus
import io.flutter.embedding.android.FlutterFragmentActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel

/**
 * Pack d'espèces « plus » (Play Asset Delivery) : état, téléchargement, suppression.
 * L'application Flutter interroge l'état régulièrement pendant un téléchargement.
 */
class MainActivity : FlutterFragmentActivity() {
    private val pack = "especes_plus"
    private lateinit var gestionnaire: AssetPackManager
    private lateinit var confirmation: ActivityResultLauncher<IntentSenderRequest>
    private var dernierEtat: AssetPackState? = null

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        gestionnaire = AssetPackManagerFactory.getInstance(applicationContext)
        confirmation = registerForActivityResult(ActivityResultContracts.StartIntentSenderForResult()) {}
        gestionnaire.registerListener { etat -> if (etat.name() == pack) dernierEtat = etat }
        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, "mycelium/pack").setMethodCallHandler { appel, resultat ->
            when (appel.method) {
                "etat" -> etat(resultat)
                "telecharger" -> gestionnaire.fetch(listOf(pack))
                    .addOnSuccessListener { resultat.success(true) }
                    .addOnFailureListener { e -> resultat.success(mapOf("statut" to "indisponible", "erreur" to (e.message ?: ""))) }
                "confirmer" -> {
                    val ok = try { gestionnaire.showConfirmationDialog(confirmation) } catch (e: Exception) { false }
                    resultat.success(ok)
                }
                "supprimer" -> gestionnaire.removePack(pack)
                    .addOnSuccessListener { resultat.success(true) }
                    .addOnFailureListener { resultat.success(false) }
                else -> resultat.notImplemented()
            }
        }
    }

    private fun etat(resultat: MethodChannel.Result) {
        val lieu = gestionnaire.getPackLocation(pack)
        if (lieu?.assetsPath() != null) {
            resultat.success(mapOf("statut" to "installe", "chemin" to lieu.assetsPath()))
            return
        }
        gestionnaire.getPackStates(listOf(pack))
            .addOnSuccessListener { etats ->
                val e = etats.packStates()[pack] ?: dernierEtat
                if (e == null) { resultat.success(mapOf("statut" to "absent", "total" to etats.totalBytes())); return@addOnSuccessListener }
                val statut = when (e.status()) {
                    AssetPackStatus.PENDING, AssetPackStatus.DOWNLOADING, AssetPackStatus.TRANSFERRING -> "telechargement"
                    AssetPackStatus.COMPLETED -> "installe"
                    AssetPackStatus.WAITING_FOR_WIFI, AssetPackStatus.REQUIRES_USER_CONFIRMATION -> "confirmation"
                    AssetPackStatus.FAILED, AssetPackStatus.CANCELED -> "echec"
                    else -> "absent"
                }
                resultat.success(mapOf(
                    "statut" to statut,
                    "octets" to e.bytesDownloaded(),
                    "total" to e.totalBytesToDownload(),
                    "erreur" to e.errorCode().toString(),
                    "chemin" to gestionnaire.getPackLocation(pack)?.assetsPath(),
                ))
            }
            .addOnFailureListener { e -> resultat.success(mapOf("statut" to "indisponible", "erreur" to (e.message ?: ""))) }
    }
}
