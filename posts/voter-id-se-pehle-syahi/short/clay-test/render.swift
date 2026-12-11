// Renders clay.metal frames on the Mac GPU and writes raw RGBA frames to stdout (pipe into ffmpeg).
// usage: render <shader.metal> <firstFrame> <endFrame> <width> <height> <samples> [aperture]
import Foundation
import Metal

struct Uni { var time: Float; var poseT: Float; var frame: Float; var samples: Float; var width: Float; var height: Float; var aperture: Float; var tileY: Float }

let a = CommandLine.arguments
let src = try! String(contentsOfFile: a[1], encoding: .utf8)
let first = Int(a[2])!, end = Int(a[3])!, W = Int(a[4])!, H = Int(a[5])!
let samples = Float(a[6])!
let aperture = a.count > 7 ? Float(a[7])! : 0.012
let fps: Float = 24

let dev = MTLCreateSystemDefaultDevice()!
let lib: MTLLibrary
do { lib = try dev.makeLibrary(source: src, options: nil) } catch { FileHandle.standardError.write("\(error)\n".data(using: .utf8)!); exit(1) }
let poseP = try! dev.makeComputePipelineState(function: lib.makeFunction(name: "poseKernel")!)
let renP = try! dev.makeComputePipelineState(function: lib.makeFunction(name: "renderKernel")!)
let queue = dev.makeCommandQueue()!
let poseBuf = dev.makeBuffer(length: 4096, options: .storageModePrivate)!
let outBuf = dev.makeBuffer(length: W * H * 4, options: .storageModeShared)!
let out = FileHandle.standardOutput
let tileH = 128

for f in first..<end {
  let t0 = Date()
  // stop-motion: poses held for two frames (animated "on twos")
  let poseT = Float(f / 2 * 2) / fps
  var u = Uni(time: Float(f) / fps, poseT: poseT, frame: Float(f), samples: samples, width: Float(W), height: Float(H), aperture: aperture, tileY: 0)
  do {
    let cb = queue.makeCommandBuffer()!
    let e = cb.makeComputeCommandEncoder()!
    e.setComputePipelineState(poseP)
    e.setBuffer(poseBuf, offset: 0, index: 0)
    e.setBytes(&u, length: MemoryLayout<Uni>.stride, index: 1)
    e.dispatchThreads(MTLSize(width: 1, height: 1, depth: 1), threadsPerThreadgroup: MTLSize(width: 1, height: 1, depth: 1))
    e.endEncoding(); cb.commit(); cb.waitUntilCompleted()
  }
  var y = 0
  while y < H {
    u.tileY = Float(y)
    let rows = min(tileH, H - y)
    let cb = queue.makeCommandBuffer()!
    let e = cb.makeComputeCommandEncoder()!
    e.setComputePipelineState(renP)
    e.setBuffer(outBuf, offset: 0, index: 0)
    e.setBytes(&u, length: MemoryLayout<Uni>.stride, index: 1)
    e.setBuffer(poseBuf, offset: 0, index: 2)
    e.dispatchThreads(MTLSize(width: W, height: rows, depth: 1), threadsPerThreadgroup: MTLSize(width: 16, height: 8, depth: 1))
    e.endEncoding(); cb.commit(); cb.waitUntilCompleted()
    if let err = cb.error { FileHandle.standardError.write("GPU error: \(err)\n".data(using: .utf8)!); exit(2) }
    y += rows
  }
  out.write(Data(bytesNoCopy: outBuf.contents(), count: W * H * 4, deallocator: .none))
  FileHandle.standardError.write(String(format: "frame %d  %.2fs\n", f, Date().timeIntervalSince(t0)).data(using: .utf8)!)
}
