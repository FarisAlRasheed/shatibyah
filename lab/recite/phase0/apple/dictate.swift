// Phase 0: transcribe WAV files with Apple's on-device DictationTranscriber (macOS/iOS 26), Arabic.
// Usage: dictate <out.jsonl> [--hints manifest.json] <file.wav>...
// --hints gives the bayt words as contextual strings (the app knows which bayt it is).   Prints one JSON line per file: {file, text, seconds}
import Speech
import AVFoundation
import Foundation

@available(macOS 26.0, *)
func run() async throws {
  let args = CommandLine.arguments
  let out = URL(fileURLWithPath: args[1])
  let locale = Locale(identifier: "ar_SA")
  let probe = DictationTranscriber(locale: locale, preset: .longDictation)
  if let req = try await AssetInventory.assetInstallationRequest(supporting: [probe]) {
    FileHandle.standardError.write("downloading Arabic model…\n".data(using: .utf8)!)
    try await req.downloadAndInstall()
  }
  var files = Array(args.dropFirst(2))
  var hints: [String: String] = [:]
  if files.first == "--hints" {
    let data = try Data(contentsOf: URL(fileURLWithPath: files[1]))
    for m in try JSONSerialization.jsonObject(with: data) as! [[String: Any]] {
      hints[m["wav"] as! String] = m["expected"] as? String
    }
    files.removeFirst(2)
  }
  var lines = ""
  for path in files {
    let t0 = Date()
    let transcriber = DictationTranscriber(locale: locale, preset: .longDictation)
    let analyzer = SpeechAnalyzer(modules: [transcriber])
    if let h = hints[(path as NSString).lastPathComponent] {
      let ctx = AnalysisContext()
      ctx.contextualStrings[.general] = h.components(separatedBy: " ")
      try await analyzer.setContext(ctx)
    }
    let collect = Task { () -> String in
      var s = ""
      for try await r in transcriber.results where r.isFinal { s += String(r.text.characters) + " " }
      return s
    }
    let file = try AVAudioFile(forReading: URL(fileURLWithPath: path))
    if let last = try await analyzer.analyzeSequence(from: file) {
      try await analyzer.finalizeAndFinish(through: last)
    } else {
      await analyzer.cancelAndFinishNow()
    }
    let text = try await collect.value.trimmingCharacters(in: .whitespaces)
    let rec: [String: Any] = ["file": (path as NSString).lastPathComponent, "text": text,
                              "seconds": Date().timeIntervalSince(t0)]
    let d = try JSONSerialization.data(withJSONObject: rec)
    lines += String(data: d, encoding: .utf8)! + "\n"
    print((path as NSString).lastPathComponent, text)
  }
  try lines.write(to: out, atomically: true, encoding: .utf8)
}

let sem = DispatchSemaphore(value: 0)
Task {
  do { if #available(macOS 26.0, *) { try await run() } } catch { print("ERROR", error) }
  sem.signal()
}
sem.wait()
