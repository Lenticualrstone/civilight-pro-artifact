// 사용: film <화면.dc.html> <폭> <높이> <그림 폴더> <간격 ms> <가장 긴 시간 ms> <"calm dark"> <먼저 돌릴 js 파일 또는 ""> <check.js>
// 움직이는 시안을 시계를 손으로 넘기며 찍는다. 시연을 처음부터 끝까지 돌리고, 콘솔 오류와 시연 뒤의 여백을 함께 본다.
import WebKit
import AppKit
let a = CommandLine.arguments, w = Double(a[2])!, h = Double(a[3])!, every = Int(a[5])!, most = Int(a[6])!
let app = NSApplication.shared; app.setActivationPolicy(.prohibited)
var bad = false
class D: NSObject, WKNavigationDelegate {
  func webView(_ v: WKWebView, didFinish n: WKNavigation!) { Task { @MainActor in
    @MainActor func js(_ s: String) async -> String { do { return try await v.callAsyncJavaScript(s, contentWorld: .page) as? String ?? "" } catch { bad = true; return "오류 \((error as NSError).userInfo["WKJavaScriptExceptionMessage"] ?? error)" } }
    @MainActor func shot(_ n: Int) async { let c = WKSnapshotConfiguration(); c.rect = CGRect(x: 0, y: 0, width: w, height: h); c.snapshotWidth = NSNumber(value: w / 2 * 1.4)
      if let i = try? await v.takeSnapshot(configuration: c), let t = i.tiffRepresentation, let b = NSBitmapImageRep(data: t), let p = b.representation(using: .png, properties: [:]) { try? p.write(to: URL(fileURLWithPath: a[4] + String(format: "/f%06d.png", n))) } }
    for _ in 0..<100 { if await js("return window.__an ? '1' : ''") == "1" { break }; try? await Task.sleep(nanoseconds: 100_000_000) }
    if await js("return window.__an ? '1' : ''") != "1" { print("오류 화면이 켜지지 않음: " + (await js("return (window.errs || []).join(' / ') + document.body.innerText.slice(0, 300)"))); exit(1) }
    _ = await js("await document.fonts.ready; __an.test.manual(); return ''")
    for k in a[7].split(separator: " ") { _ = await js("document.querySelector('[data-ctl=\"\(k)\"]').click(); return ''") }
    if !a[8].isEmpty, let s = try? String(contentsOfFile: a[8], encoding: .utf8) { print(await js(s)); await shot(0); print(await js("return (window.errs || []).join('\\n')")); exit(bad ? 1 : 0) }
    _ = await js("window.__p = __an.test.play(); return ''"); await shot(0)
    var t = 0; while t < most { t += every; _ = await js("await __an.test.run(\(every)); return ''"); try? await Task.sleep(nanoseconds: 40_000_000); await shot(t); if await js("return __an.test.busy() ? '1' : ''") != "1" { break } }
    if t >= most { print("오류 시연이 \(most)ms 안에 끝나지 않음"); bad = true }
    let e = await js("return (window.errs || []).concat(__an.err || []).join('\\n')"); if !e.isEmpty { print("오류 " + e); bad = true }
    if let c = try? String(contentsOfFile: a[9], encoding: .utf8) { let r = await js(c + "\nawait __an.test.run(1200); document.querySelectorAll('.scroll').forEach(e => { e.scrollTop = e.dataset.scroll === 'up' ? 1e6 : 0; }); return (window.uiCheck(document.querySelector('.an'), '시연 뒤') || []).join('\\n')"); print(r.isEmpty ? "시연 뒤 여백 0곳" : "시연 뒤 여백\n" + r) }
    let r2 = await js("const a = document.querySelector('.stage'); __an.test.reset(); const x = a.innerHTML; await __an.test.play; return ''"); _ = r2
    print("시연 \(t)ms"); exit(bad ? 1 : 0)
  } }
}
let u = WKUserContentController(); u.addUserScript(WKUserScript(source: "window.errs=[];addEventListener('error',e=>errs.push(e.message+' '+(e.lineno||'')));addEventListener('unhandledrejection',e=>errs.push('약속 '+(e.reason&&e.reason.stack||e.reason)));const ce=console.error;console.error=(...x)=>{errs.push(x.map(String).join(' '));ce(...x)}", injectionTime: .atDocumentStart, forMainFrameOnly: true))
let cfg = WKWebViewConfiguration(); cfg.userContentController = u
let win = NSWindow(contentRect: NSRect(x: -4000, y: 0, width: w, height: h), styleMask: [.borderless], backing: .buffered, defer: false)
let d = D(), v = WKWebView(frame: CGRect(x: 0, y: 0, width: w, height: h), configuration: cfg); v.navigationDelegate = d; win.contentView = v; win.orderBack(nil)
let f = URL(fileURLWithPath: a[1]); v.loadFileURL(f, allowingReadAccessTo: f.deletingLastPathComponent().deletingLastPathComponent())
DispatchQueue.main.asyncAfter(deadline: .now() + 400) { print("오류 시간 초과"); exit(2) }
app.run()
