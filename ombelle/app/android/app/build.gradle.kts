import java.util.Properties

plugins {
    id("com.android.application")
    // The Flutter Gradle Plugin must be applied after the Android and Kotlin Gradle plugins.
    id("dev.flutter.flutter-gradle-plugin")
}

// Clé d'envoi d'ombelle (ombelle/signature, jamais versionnée).
val dossierSignature = rootProject.file("../../signature")
val signature = Properties().apply {
    val f = File(dossierSignature, "keystore.properties")
    if (f.exists()) f.inputStream().use { load(it) }
}

android {
    namespace = "fr.ombelle.ombelle"
    // Chaque app de la gamme est un pack téléchargé à la demande (préparés par ombelle/preparer_packs.sh)
    assetPacks += listOf(":pack_mycelium", ":pack_sylve", ":pack_sente", ":pack_estran", ":pack_mue")
    compileSdk = flutter.compileSdkVersion
    ndkVersion = flutter.ndkVersion

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    defaultConfig {
        applicationId = "fr.ombelle.ombelle"
        minSdk = flutter.minSdkVersion
        targetSdk = flutter.targetSdkVersion
        versionCode = flutter.versionCode
        versionName = flutter.versionName
    }

    signingConfigs {
        create("publication") {
            if (signature.getProperty("storeFile") != null) {
                storeFile = File(dossierSignature, File(signature.getProperty("storeFile")).name)
                storePassword = signature.getProperty("storePassword")
                keyAlias = signature.getProperty("keyAlias")
                keyPassword = signature.getProperty("keyPassword")
            }
        }
    }

    buildTypes {
        release {
            // Un AAB pour le Play Store doit toujours être signé avec la clé d'ombelle : on refuse de le construire sans elle.
            if (signature.getProperty("storeFile") == null && gradle.startParameter.taskNames.any { it.contains("bundle", ignoreCase = true) }) {
                throw GradleException("Clé de signature absente (ombelle/signature/keystore.properties) : l'AAB serait signé avec la clé de debug.")
            }
            signingConfig = if (signature.getProperty("storeFile") != null) signingConfigs.getByName("publication") else signingConfigs.getByName("debug")
            // règles R8 de WorkManager (embarqué par Play Asset Delivery) : sans elles, l'app plante au démarrage
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
}

kotlin {
    compilerOptions {
        jvmTarget = org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17
    }
}

flutter {
    source = "../.."
}

dependencies {
    // Téléchargement à la demande des apps de la gamme (Play Asset Delivery)
    implementation("com.google.android.play:asset-delivery:2.3.0")
}
