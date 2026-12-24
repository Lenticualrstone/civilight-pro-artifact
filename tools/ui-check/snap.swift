// 사용: snap <보기.html> <그림.png> <폭> <높이>
// 화면을 그린 뒤 페이지의 window.report(문자열)를 찍고 그림을 저장한다. 네트워크는 글꼴에만 쓴다.
import WebKit
import AppKit
let a = CommandLine.arguments, w = Double(a[3])!, h = Double(a[4])!
let app = NSApplication.shared; app.setActivationPolicy(.prohibited)
class D: NSObject, WKNavigationDelegate {
  func webView(_ v: WKWebView, didFinish n: WKNavigation!) {
    v.callAsyncJavaScript("await document.fonts.ready; await new Promise(r => setTimeout(r, 300)); if (!window.report || (window.uiErrors || []).length) throw new Error('검사 스크립트가 돌지 않음: ' + (window.uiErrors || []).join(' / ')); return window.report()", in: nil, in: .page) { r in
      switch r { case .success(let x): print(x as? String ?? ""); case .failure(let e): print("오류 \(e)"); exit(1) }
      let c = WKSnapshotConfiguration(); c.rect = CGRect(x: 0, y: 0, width: w, height: h); c.snapshotWidth = NSNumber(value: min(w, 1900) / 2)
      v.takeSnapshot(with: c) { i, e in
        guard let i = i, let t = i.tiffRepresentation, let r = NSBitmapImageRep(data: t), let p = r.representation(using: .png, properties: [:]) else { print("오류 그림"); exit(1) }
        try! p.write(to: URL(fileURLWithPath: a[2])); exit(0)
      }
    }
  }
}
let d = D(), v = WKWebView(frame: CGRect(x: 0, y: 0, width: w, height: h)); v.navigationDelegate = d
let u = URL(fileURLWithPath: a[1]); v.loadFileURL(u, allowingReadAccessTo: u.deletingLastPathComponent())
DispatchQueue.main.asyncAfter(deadline: .now() + 30) { print("오류 시간 초과"); exit(2) }
app.run()
