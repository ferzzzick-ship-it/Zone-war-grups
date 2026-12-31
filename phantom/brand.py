from pathlib import Path
import re
base=Path("app/src/main")
for p in base.glob("res/values*/strings.xml"):
    s=p.read_text()
    s=re.sub(r'(<string name="app_name">).*?(</string>)',r'\g<1>NIGHT Connect\2',s)
    p.write_text(s)
manifest=base/"AndroidManifest.xml"
s=manifest.read_text().replace('@mipmap/ic_launcher_round','@drawable/night_shield').replace('@mipmap/ic_launcher','@drawable/night_shield')
manifest.write_text(s)
(base/"res/drawable/night_shield.xml").write_text("""<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
<path android:fillColor="#101522" android:pathData="M0,0H108V108H0Z"/>
<path android:fillColor="#153D49" android:strokeColor="#42F5D1" android:strokeWidth="3" android:pathData="M54,12L89,26V54Q89,80 54,96Q19,80 19,54V26Z"/>
<path android:fillColor="#42F5D1" android:pathData="M60,23L35,58H52L46,85L75,46H57Z"/>
</vector>""")
p=base/"res/layout/activity_main.xml"
s=p.read_text()
anchor='    <include layout="@layout/app_toolbar" />'
assert anchor in s
s=s.replace(anchor,anchor+"""
    <TextView android:layout_width="match_parent" android:layout_height="wrap_content" android:gravity="center" android:padding="12dp" android:text="PHANTOM 1.2 • YouTube / Telegram / ChatGPT / Instagram" android:textColor="#42F5D1" android:background="#101522" android:textStyle="bold" />
    <Button android:id="@+id/night_all" android:layout_width="match_parent" android:layout_height="wrap_content" android:text="Подключить всё" />
    <Button android:id="@+id/night_gpt" android:layout_width="match_parent" android:layout_height="wrap_content" android:text="ChatGPT — проверить доступ" />
    <Button android:id="@+id/night_instagram" android:layout_width="match_parent" android:layout_height="wrap_content" android:text="Instagram — проверить доступ" />
""")
p.write_text(s)
p=base/"java/io/github/romanvht/byedpi/activities/MainActivity.kt"
s=p.read_text()
anchor='        setupToolbar()'
assert anchor in s
s=s.replace(anchor,anchor+"""
        androidx.appcompat.app.AppCompatDelegate.setDefaultNightMode(androidx.appcompat.app.AppCompatDelegate.MODE_NIGHT_YES)
        binding.nightAll?.setOnClickListener {
            if (!TgWsProxyService.isRunning.value) binding.tgWsToggleButton.performClick()
            if (appStatus.first != AppStatus.Running) binding.statusButtonCard.performClick()
        }
        binding.nightGpt?.setOnClickListener {
            lifecycleScope.launch(Dispatchers.IO) {
                val result = runCatching {
                    val c = java.net.URL("https://chatgpt.com/").openConnection() as java.net.HttpURLConnection
                    try {
                        c.connectTimeout = 10000
                        c.readTimeout = 10000
                        "HTTP " + c.responseCode
                    } finally { c.disconnect() }
                }.getOrElse { "Нет ответа: " + it.javaClass.simpleName }
                kotlinx.coroutines.withContext(Dispatchers.Main) {
                    AlertDialog.Builder(this@MainActivity).setTitle("Диагностика ChatGPT")
                        .setMessage(result + "\\nОтвет сервера не гарантирует доступ к аккаунту.")
                        .setPositiveButton("Открыть") { _, _ ->
                            runCatching { startActivity(Intent(Intent.ACTION_VIEW, android.net.Uri.parse("https://chatgpt.com/"))) }
                        }.setNegativeButton(android.R.string.cancel, null).show()
                }
            }
        }
        binding.nightInstagram?.setOnClickListener {
            lifecycleScope.launch(Dispatchers.IO) {
                val result = runCatching {
                    val c = java.net.URL("https://www.instagram.com/").openConnection() as java.net.HttpURLConnection
                    try {
                        c.connectTimeout = 10000
                        c.readTimeout = 10000
                        "HTTP " + c.responseCode
                    } finally { c.disconnect() }
                }.getOrElse { "Нет ответа: " + it.javaClass.simpleName }
                kotlinx.coroutines.withContext(Dispatchers.Main) {
                    AlertDialog.Builder(this@MainActivity).setTitle("Диагностика Instagram")
                        .setMessage(result + "\\nОтвет сервера не гарантирует доступ к аккаунту.")
                        .setPositiveButton("Открыть") { _, _ ->
                            runCatching { startActivity(Intent(Intent.ACTION_VIEW, android.net.Uri.parse("https://www.instagram.com/"))) }
                        }.setNegativeButton(android.R.string.cancel, null).show()
                }
            }
        }
""")
p.write_text(s)

gradle=Path("app/build.gradle.kts")
s=gradle.read_text()
s=re.sub(r'versionCode\s*=\s*\d+', 'versionCode = 33', s)
s=re.sub(r'versionName\s*=\s*"[^"]+"', 'versionName = "1.2-Phantom"', s)
gradle.write_text(s)
