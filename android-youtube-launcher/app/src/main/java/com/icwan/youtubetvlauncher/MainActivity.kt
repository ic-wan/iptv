package com.icwan.youtubetvlauncher

import android.app.Activity
import android.content.ActivityNotFoundException
import android.content.Intent
import android.graphics.Color
import android.net.Uri
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.view.WindowManager
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView

class MainActivity : Activity() {
    private lateinit var input: EditText
    private lateinit var status: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        buildScreen()
        handleIncomingIntent(intent)
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        setIntent(intent)
        handleIncomingIntent(intent)
    }

    private fun buildScreen() {
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setPadding(48, 32, 48, 32)
            setBackgroundColor(Color.rgb(18, 18, 18))
        }
        val title = TextView(this).apply {
            text = "YouTube TV Launcher"
            textSize = 28f
            setTextColor(Color.WHITE)
            gravity = Gravity.CENTER
        }
        val subtitle = TextView(this).apply {
            text = "Masukkan URL YouTube atau Video ID"
            textSize = 16f
            setTextColor(Color.LTGRAY)
            gravity = Gravity.CENTER
        }
        input = EditText(this).apply {
            hint = "https://www.youtube.com/watch?v=..."
            textSize = 18f
            setSingleLine(true)
            setTextColor(Color.WHITE)
            setHintTextColor(Color.GRAY)
            setSelectAllOnFocus(true)
            isFocusable = true
            isFocusableInTouchMode = true
        }
        val play = Button(this).apply {
            text = "PUTAR DI YOUTUBE"
            textSize = 18f
            isFocusable = true
            setOnClickListener { playInput() }
        }
        status = TextView(this).apply {
            text = "Siap. Pilih video untuk membuka aplikasi YouTube resmi."
            textSize = 14f
            setTextColor(Color.LTGRAY)
            gravity = Gravity.CENTER
        }
        root.addView(title, matchWrap())
        root.addView(subtitle, matchWrap(16))
        root.addView(input, matchWrap(28))
        root.addView(play, matchWrap(20))
        root.addView(status, matchWrap(24))
        setContentView(root)
        input.requestFocus()
    }

    private fun matchWrap(top: Int = 0) = LinearLayout.LayoutParams(
        LinearLayout.LayoutParams.MATCH_PARENT,
        LinearLayout.LayoutParams.WRAP_CONTENT
    ).apply { topMargin = top }

    private fun handleIncomingIntent(intent: Intent?) {
        if (intent == null) return
        val incoming = when (intent.action) {
            Intent.ACTION_SEND -> intent.getStringExtra(Intent.EXTRA_TEXT)
            "com.icwan.youtubetvlauncher.PLAY" -> intent.getStringExtra("video_url")
                ?: intent.getStringExtra("video_id")
            else -> intent.dataString
        }?.trim().orEmpty()

        val diagnostic = buildString {
            append("Intent: ").append(intent.action ?: "(tanpa action)")
            append("\\nTipe: ").append(intent.type ?: "(tanpa MIME)")
            append("\\nSkema: ").append(intent.data?.scheme ?: "(tanpa URI)")
            append("\\nData: ").append(intent.dataString ?: "(kosong)")
            append("\\nExtras: ").append(intent.extras?.keySet()?.joinToString() ?: "(kosong)")
        }
        if (incoming.isNotEmpty()) {
            input.setText(incoming)
            val id = YouTubeUrlParser.videoId(incoming)
            if (id != null) {
                openYouTube(id)
                showStatus("$diagnostic\\nVideo ID: $id")
            } else {
                showStatus("$diagnostic\\nURL diterima, tetapi bukan URL video YouTube yang dikenali.")
            }
        } else {
            showStatus(diagnostic)
        }
    }

    private fun playInput() {
        val id = YouTubeUrlParser.videoId(input.text.toString())
        if (id == null) {
            showStatus("Video ID tidak valid. Gunakan URL YouTube atau ID 11 karakter.")
            return
        }
        openYouTube(id)
    }

    private fun openYouTube(videoId: String) {
        val candidates = listOf(
            "com.google.android.youtube.tv",
            "com.google.android.youtube"
        )
        val youtubeUri = Uri.parse("https://www.youtube.com/watch?v=$videoId")
        val appUri = Uri.parse("vnd.youtube:$videoId")

        for (packageName in candidates) {
            val intents = listOf(
                Intent(Intent.ACTION_VIEW, appUri).setPackage(packageName),
                Intent(Intent.ACTION_VIEW, youtubeUri).setPackage(packageName)
            )
            for (launchIntent in intents) {
                try {
                    launchIntent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                    startActivity(launchIntent)
                    showStatus("Membuka YouTube: $videoId")
                    return
                } catch (_: ActivityNotFoundException) {
                    // Try the next official YouTube URI/package combination.
                } catch (_: SecurityException) {
                    // Continue with the next safe fallback.
                }
            }
        }

        try {
            startActivity(Intent(Intent.ACTION_VIEW, youtubeUri))
            showStatus("Membuka tautan YouTube melalui aplikasi yang tersedia.")
        } catch (_: ActivityNotFoundException) {
            showStatus("Aplikasi YouTube tidak ditemukan. Pasang atau perbarui YouTube resmi.")
        } catch (_: SecurityException) {
            showStatus("Android menolak pembukaan aplikasi YouTube.")
        }
    }

    private fun showStatus(message: String) {
        status.text = message
    }
}
