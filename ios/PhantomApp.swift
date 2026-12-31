import SwiftUI
import Foundation

@main
struct PhantomApp: App {
    var body: some Scene {
        WindowGroup { PhantomView().preferredColorScheme(.dark) }
    }
}

struct PhantomView: View {
    @State private var results: [String: String] = [:]
    @State private var busy = false
    let services = [("YouTube", "https://www.youtube.com", "play.rectangle.fill"), ("Telegram", "https://telegram.org", "paperplane.fill"), ("ChatGPT", "https://chatgpt.com", "sparkles")]
    var body: some View {
        ScrollView {
            VStack(spacing: 18) {
                Image(systemName: "bolt.shield.fill").font(.system(size: 70)).foregroundStyle(.mint)
                Text("NIGHT CONNECT").font(.title.bold())
                Text("P H A N T O M").foregroundStyle(.mint)
                Button { Task { await checkAll() } } label: {
                    Label(busy ? "Проверка…" : "Проверить все сервисы", systemImage: "power").frame(maxWidth: .infinity).padding()
                }.buttonStyle(.borderedProminent).tint(.mint).disabled(busy)
                ForEach(services, id: \.0) { service in
                    VStack(alignment: .leading) {
                        Label(service.0, systemImage: service.2).font(.headline)
                        Text(results[service.0] ?? "Не проверено").font(.caption).foregroundStyle(.secondary)
                        if let url = URL(string: service.1) { Link("Открыть", destination: url) }
                    }.frame(maxWidth: .infinity, alignment: .leading).padding().background(.white.opacity(0.07), in: RoundedRectangle(cornerRadius: 16))
                }
                Text("Диагностическая версия. Сетевой туннель ещё не реализован.").font(.footnote).foregroundStyle(.secondary)
                Text("Ferzzzick • iOS Edition").font(.caption)
            }.padding(24)
        }.background(Color(red: 0.04, green: 0.06, blue: 0.10))
    }
    @MainActor func checkAll() async {
        busy = true
        defer { busy = false }
        for service in services {
            guard let url = URL(string: service.1) else { continue }
            do {
                let (_, response) = try await URLSession.shared.data(for: URLRequest(url: url, timeoutInterval: 10))
                results[service.0] = "HTTP " + String((response as? HTTPURLResponse)?.statusCode ?? 0)
            } catch { results[service.0] = "Нет ответа" }
        }
    }
}
