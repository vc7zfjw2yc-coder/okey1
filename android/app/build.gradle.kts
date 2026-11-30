plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}
android {
    namespace = "com.alikiyak.okey"
    compileSdk = 34
    defaultConfig {
        applicationId = "com.alikiyak.okey"
        minSdk = 24
        targetSdk = 34
        versionCode = 5
        versionName = "1.3.1"
    }
    signingConfigs {
        create("sabit") {
            storeFile = file("okey.jks"); storePassword = "okey12345"
            keyAlias = "okey"; keyPassword = "okey12345"
        }
    }
    buildTypes {
        getByName("release") { isMinifyEnabled = false; signingConfig = signingConfigs.getByName("sabit") }
        getByName("debug") { signingConfig = signingConfigs.getByName("sabit") }
    }
    compileOptions { sourceCompatibility = JavaVersion.VERSION_17; targetCompatibility = JavaVersion.VERSION_17 }
    kotlinOptions { jvmTarget = "17" }
    lint { checkReleaseBuilds = false; abortOnError = false }
}
