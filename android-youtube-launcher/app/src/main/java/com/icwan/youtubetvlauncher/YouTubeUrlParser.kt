package com.icwan.youtubetvlauncher

object YouTubeUrlParser {
    private val idPattern = Regex("^[A-Za-z0-9_-]{11}$")

    fun videoId(input: String): String? {
        val value = input.trim()
        if (idPattern.matches(value)) return value

        val normalized = if (value.startsWith("//")) "https:$value" else value
        val candidate = runCatching {
            val uri = java.net.URI(normalized)
            val host = (uri.host ?: "").lowercase().removePrefix("www.")
            when {
                host == "youtu.be" -> uri.path.trim('/').substringBefore('/')
                host == "youtube.com" || host.endsWith(".youtube.com") -> {
                    val path = uri.path.orEmpty()
                    when {
                        path == "/watch" -> uri.rawQuery.orEmpty()
                            .split('&')
                            .firstOrNull { it.substringBefore('=') == "v" }
                            ?.substringAfter('=', "")
                        path.startsWith("/shorts/") ||
                            path.startsWith("/live/") ||
                            path.startsWith("/embed/") -> path.split('/').getOrNull(2)
                        else -> null
                    }
                }
                else -> null
            }
        }.getOrNull()?.substringBefore('&')?.substringBefore('?')

        return candidate?.takeIf { idPattern.matches(it) }
    }
}
