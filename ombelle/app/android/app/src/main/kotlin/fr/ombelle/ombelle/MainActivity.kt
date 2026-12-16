package fr.ombelle.ombelle

import android.content.Intent
import android.net.Uri
import android.os.Build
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
 * - « ombelle/packs » : les apps de la gamme, téléchargées à la demande (Play Asset Delivery).
 * - « ombelle/partage » : carnet envoyé par une app séparée (« Envoyer mon carnet vers ombelle »).
 */
class MainActivity : FlutterFragmentActivity() {
    private lateinit var gestionnaire: AssetPackManager
    private lateinit var confirmation: ActivityResultLauncher<IntentSenderRequest>
    private val derniersEtats = mutableMapOf<String, AssetPackState>()
    private var carnetRecu: String? = null

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        gestionnaire = AssetPackManagerFactory.getInstance(applicationContext)
        confirmation = registerForActivityResult(ActivityResultContracts.StartIntentSenderForResult()) {}
        gestionnaire.registerListener { etat -> derniersEtats[etat.name()] = etat }
        lireIntent(intent)
        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, "ombelle/packs").setMethodCallHandler { appel, resultat ->
            val pack = appel.argument<String>("pack") ?: ""
            when (appel.method) {
                "etat" -> etat(pack, resultat)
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
        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, "ombelle/partage").setMethodCallHandler { appel, resultat ->
            if (appel.method == "recu") {
                resultat.success(carnetRecu)
                carnetRecu = null
            } else resultat.notImplemented()
        }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        lireIntent(intent)
    }

    /** Fichier de carnet partagé vers ombelle : son contenu est gardé jusqu'à ce que Flutter le demande. */
    private fun lireIntent(intent: Intent?) {
        if (intent == null) return
        val uri: Uri? = when (intent.action) {
            Intent.ACTION_SEND -> if (Build.VERSION.SDK_INT >= 33) intent.getParcelableExtra(Intent.EXTRA_STREAM, Uri::class.java)
                else @Suppress("DEPRECATION") intent.getParcelableExtra(Intent.EXTRA_STREAM)
            Intent.ACTION_VIEW -> intent.data
            else -> null
        }
        if (uri == null) return
        carnetRecu = try {
            contentResolver.openInputStream(uri)?.use { it.readBytes().toString(Charsets.UTF_8) }
        } catch (e: Exception) { null }
    }

    private fun etat(pack: String, resultat: MethodChannel.Result) {
        val lieu = gestionnaire.getPackLocation(pack)
        if (lieu?.assetsPath() != null) {
            resultat.success(mapOf("statut" to "installe", "chemin" to lieu.assetsPath()))
            return
        }
        gestionnaire.getPackStates(listOf(pack))
            .addOnSuccessListener { etats ->
                val e = etats.packStates()[pack] ?: derniersEtats[pack]
                if (e == null) { resultat.success(mapOf("statut" to "absent", "total" to etats.totalBytes())); return@addOnSuccessListener }
                val statut = when (e.status()) {
                    AssetPackStatus.PENDING, AssetPackStatus.DOWNLOADING, AssetPackStatus.TRANSFERRING -> "telechargement"
                    AssetPackStatus.COMPLETED -> "installe"
                    AssetPackStatus.WAITING_FOR_WIFI, AssetPackStatus.REQUIRES_USER_CONFIRMATION -> "confirmation"
                    AssetPackStatus.FAILED, AssetPackStatus.CANCELED -> "absent"
                    else -> "absent"
                }
                resultat.success(mapOf(
                    "statut" to statut,
                    "octets" to e.bytesDownloaded(),
                    "total" to e.totalBytesToDownload(),
                    "chemin" to gestionnaire.getPackLocation(pack)?.assetsPath(),
                ))
            }
            .addOnFailureListener { e -> resultat.success(mapOf("statut" to "indisponible", "erreur" to (e.message ?: ""))) }
    }
}
