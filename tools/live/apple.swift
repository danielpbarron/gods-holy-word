// Asks Apple's own frameworks about a finished Live Photo, on a Mac:   swiftc apple.swift -o /tmp/apple && /tmp/apple IMG_1924.pvt
// Reads only the two files in the folder. Opens no window, and adds nothing to the Photos library.
import AppKit
import AVFoundation
import Photos
import UniformTypeIdentifiers
import Vision

let dir = URL(fileURLWithPath: CommandLine.arguments[1]), name = dir.deletingPathExtension().lastPathComponent
let heic = dir.appendingPathComponent(name + ".HEIC"), mov = dir.appendingPathComponent(name + ".MOV")
print("macOS", ProcessInfo.processInfo.operatingSystemVersionString)
if let v = try? dir.resourceValues(forKeys: [.contentTypeKey, .isPackageKey]) { print("the folder is", v.contentType?.identifier ?? "of no known type", "package:", v.isPackage ?? false) }

let src = CGImageSourceCreateWithURL(heic as CFURL, nil)!, props = CGImageSourceCopyPropertiesAtIndex(src, 0, nil) as! [String: Any]
let maker = props[kCGImagePropertyMakerAppleDictionary as String] as? [String: Any], id = maker?["17"] as? String ?? "none"
let pic = CGImageSourceCreateImageAtIndex(src, 0, nil)!
print("still:", pic.width, "x", pic.height, pic.colorSpace?.name ?? "no color space" as CFString, "id", id)

let asset = AVURLAsset(url: mov)
for i in asset.metadata { print("movie:", i.identifier?.rawValue ?? "?", "=", i.value ?? "nil", i.dataType ?? "") }
for t in asset.tracks { print("track", t.trackID, t.mediaType.rawValue, t.timeRange.start.seconds, "+", t.timeRange.duration.seconds, "s", t.naturalSize, t.nominalFrameRate, "a second, playable", t.isPlayable, "decodable", t.isDecodable) }
for t in asset.tracks(withMediaType: .metadata) {
    let reader = try AVAssetReader(asset: asset), out = AVAssetReaderTrackOutput(track: t, outputSettings: nil); reader.add(out)
    let ad = AVAssetReaderOutputMetadataAdaptor(assetReaderTrackOutput: out); reader.startReading(); var n = 0
    while let g = ad.nextTimedMetadataGroup() {
        if n == 0 { print("track", t.trackID, "first record at", g.timeRange.start.seconds, "s:"); for i in g.items { print("   ", i.identifier?.rawValue ?? "?", i.dataType ?? "", "\(i.value.map { "\($0)" } ?? "nil")".prefix(90)) } }
        n += 1
    }
    print("track", t.trackID, "has", n, "records; reader", reader.status.rawValue == 2 ? "finished" : "stopped: \(String(describing: reader.error))")
}

func ask(_ what: String, _ urls: [URL]) {
    var done = false
    PHLivePhoto.request(withResourceFileURLs: urls, placeholderImage: nil, targetSize: .zero, contentMode: .aspectFit) { photo, info in
        let rough = (info[PHLivePhotoInfoIsDegradedKey] as? NSNumber)?.boolValue ?? false
        print(what, photo == nil ? "NOT a Live Photo" : "a Live Photo, \(photo!.size)", rough ? "(first rough answer)" : "(final answer)", "error:", info[PHLivePhotoInfoErrorKey] ?? "none")
        if let p = photo, !rough { for r in PHAssetResource.assetResources(for: p) { print("    part", r.type.rawValue, "(1 is the photo, 9 its movie)", r.originalFilename, r.uniformTypeIdentifier) } }
        if !rough { done = true }
    }
    let end = Date().addingTimeInterval(20)
    while !done && Date() < end { RunLoop.main.run(until: Date().addingTimeInterval(0.05)) }
    if !done { print(what, "no final answer in 20 seconds") }
}
ask("PhotoKit on this pair:", [heic, mov])
var d = try Data(contentsOf: mov)
if let r = d.range(of: Data(id.utf8)) {      // the same movie under another id, to see that PhotoKit does say no
    d.replaceSubrange(r, with: Data("00000000-0000-4000-8000-000000000000".utf8)); let wrong = FileManager.default.temporaryDirectory.appendingPathComponent("wrong-\(getpid()).MOV")
    try d.write(to: wrong); ask("PhotoKit on a movie with another id:", [heic, wrong]); try FileManager.default.removeItem(at: wrong)
}

let gen = AVAssetImageGenerator(asset: asset); gen.requestedTimeToleranceBefore = .zero; gen.requestedTimeToleranceAfter = .zero
func frame(_ s: Double) -> CGImage? { try? gen.copyCGImage(at: CMTime(seconds: s, preferredTimescale: 600), actualTime: nil) }
func codes(_ im: CGImage) -> [String] { let r = VNDetectBarcodesRequest(); try? VNImageRequestHandler(cgImage: im).perform([r]); return (r.results ?? []).compactMap { $0.payloadStringValue } }
print("Apple's reader, still:", codes(pic)); var seen = [String: Int]()
for k in 0..<15 { if let f = frame(Double(k) / 5) { for c in codes(f) { seen[c, default: 0] += 1 } } }
print("Apple's reader, 15 moments of the movie:", seen)
let W = 886, H = 1920
func rgb(_ im: CGImage) -> [UInt8] {
    let c = CGContext(data: nil, width: W, height: H, bitsPerComponent: 8, bytesPerRow: W * 4, space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
    c.interpolationQuality = .high; c.draw(im, in: CGRect(x: 0, y: 0, width: W, height: H)); return Array(UnsafeBufferPointer(start: c.data!.bindMemory(to: UInt8.self, capacity: W * 4 * H), count: W * 4 * H))
}
if let f = frame(1.5) {
    print("frame at the still:", f.width, "x", f.height, f.colorSpace?.name ?? "no color space" as CFString); let a = rgb(pic), b = rgb(f)
    for (n, x, y) in [("cream", 120, 700), ("sky", 820, 1100), ("glow", 440, 1400), ("red", 106, 900), ("yellow", 820, 664), ("night", 600, 60)] { let o = (y * W + x) * 4; print("   ", n, "still", Array(a[o..<o + 3]), "movie", Array(b[o..<o + 3])) }
}
