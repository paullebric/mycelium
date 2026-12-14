import java.util.Properties

plugins {
    id("com.android.application")
    // The Flutter Gradle Plugin must be applied after the Android and Kotlin Gradle plugins.
    id("dev.flutter.flutter-gradle-plugin")
}

// Signature de la version publiée : la même clé que l'app actuelle (app-android/signature, jamais publiée).
val dossierSignature = rootProject.file("../../app-android/signature")
val signature = Properties().apply {
    val f = File(dossierSignature, "keystore.properties")
    if (f.exists()) f.inputStream().use { load(it) }
}
// APK de test : -Pproto=true → identifiant à part, s'installe à côté de l'app du Play Store
val proto = (project.findProperty("proto") as String?) == "true"

android {
    namespace = "fr.mycelium.carte"
    assetPacks += listOf(":especes_plus") // pack d'espèces téléchargé à la demande
    buildFeatures { resValues = true }
    compileSdk = flutter.compileSdkVersion
    ndkVersion = flutter.ndkVersion

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    defaultConfig {
        // TODO: Specify your own unique Application ID (https://developer.android.com/studio/build/application-id.html).
        applicationId = if (proto) "fr.mycelium.carte.proto" else "fr.mycelium.carte"
        resValue("string", "nom_app", if (proto) "mycélium Flutter" else "mycélium")
        // You can update the following values to match your application needs.
        // For more information, see: https://flutter.dev/to/review-gradle-config.
        minSdk = flutter.minSdkVersion
        targetSdk = flutter.targetSdkVersion
        // Uses the version code from pubspec.yaml. When using split APKs, 1000 * ABI_VERSION
        // is added automatically by Flutter. (https://developer.android.com/studio/build/configure-apk-splits#configure-APK-versions)
        // You can force using the value of versionCode by specifying the `-P force-version-code-ignoring-abi=true`
        // flag during build.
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
            // Un AAB pour le Play Store doit toujours être signé avec la clé de mycélium : on refuse de le construire sans elle.
            if (signature.getProperty("storeFile") == null && gradle.startParameter.taskNames.any { it.contains("bundle", ignoreCase = true) }) {
                throw GradleException("Clé de signature absente (app-android/signature/keystore.properties) : l'AAB serait signé avec la clé de debug.")
            }
            signingConfig = if (signature.getProperty("storeFile") != null) signingConfigs.getByName("publication") else signingConfigs.getByName("debug")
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
    // Téléchargement à la demande du pack d'espèces (Play Asset Delivery)
    implementation("com.google.android.play:asset-delivery:2.3.0")
}
