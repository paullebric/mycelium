import java.util.Properties

plugins {
    id("com.android.application")
    // The Flutter Gradle Plugin must be applied after the Android and Kotlin Gradle plugins.
    id("dev.flutter.flutter-gradle-plugin")
}

// Clé d'envoi d'Estran (estran/signature, jamais publiée). Sans elle, la version est signée avec la clé de débogage.
val dossierSignature = rootProject.file("../../signature")
val signature = Properties().apply {
    val f = File(dossierSignature, "keystore.properties")
    if (f.exists()) f.inputStream().use { load(it) }
}

android {
    namespace = "fr.ombelle.estran"
    compileSdk = flutter.compileSdkVersion
    ndkVersion = flutter.ndkVersion

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    defaultConfig {
        applicationId = "fr.ombelle.estran"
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
            if (signature.getProperty("storeFile") == null && gradle.startParameter.taskNames.any { it.contains("bundle", ignoreCase = true) }) {
                throw GradleException("Clé de signature absente (estran/signature/keystore.properties).")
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
