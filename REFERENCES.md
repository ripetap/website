# Xu Ecosystem — References & Acknowledgments Index

> **Mandatory Pre-Release Rule**: Before every release across `ripetap` and `nouoxu` (formal release, minor/major/patch release, or any delivery introducing new algorithms, papers, protocols, or technical standards), maintainers must audit and update the affected repository's root `REFERENCES.md` (ensuring `README*.md` links prominently to it) and update this ecosystem index when adding a repository or major research domain. See [`.github/RELEASE_PROCESS.md`](.github/RELEASE_PROCESS.md) and [`.github/REPOSITORY_RULES.md`](.github/REPOSITORY_RULES.md).

The Xu ecosystem stands on decades of foundational research across programming languages, compilers, operating systems, computer graphics, multimedia DSP, cryptography, networking, distributed systems, web standards, and machine learning. Each repository maintains its own code-mapped `REFERENCES.md` with verified author names, venues/years, DOI / arXiv / RFC / specification links, and source-module mappings.

## Ecosystem Bibliography Index

| Repository | Primary Domains | Bibliography |
| --- | --- | --- |
| [`xu`](https://github.com/ripetap/xu) | Compiler frontend, ownership/PCG borrow analysis, MIR optimization (`.sret` const-prop/VRP), SLP, Perceus, linear-scan/TPDE regalloc, M:N runtime, post-quantum crypto, compression (`XUPACK02`), verified self-update (`#app/updater`), numerics, sorting, imaging, tensor/tile kernels | [`REFERENCES.md`](https://github.com/ripetap/xu/blob/main/REFERENCES.md) |
| [`xuos`](https://github.com/nouoxu/xuos) | Capability microkernel, CSP IPC, async I/O rings, buddy/slab/WKdm VM, VFS, VirtIO/storage, TCP/IP, ML-KEM tunneling, Mach/kqueue/MAC bridges | [`REFERENCES.md`](https://github.com/nouoxu/xuos/blob/main/REFERENCES.md) |
| [`xubox`](https://github.com/nouoxu/xubox) | OCI Image/Distribution/Runtime v1.1–v1.2, Kubernetes reconciliation, VirtIO v1.2, FDT v17, ARM PSCI/GICv3, 9P2000.L, POSIX PAX tar, GZIP/ZSTD, Ed25519 + ML-DSA-65 | [`REFERENCES.md`](https://github.com/nouoxu/xubox/blob/main/REFERENCES.md) |
| [`nexus`](https://github.com/nouoxu/nexus) | Real-time PBR, IBL, DDGI, visibility buffer, volumetric fog, CSM/PCSS/GTAO/TAA/SSR, QEM/CSG/MikkTSpace, FABRIK/DQS, XPBD, BVH, RVO, spatial audio | [`REFERENCES.md`](https://github.com/nouoxu/nexus/blob/main/REFERENCES.md) |
| [`xum`](https://github.com/nouoxu/xum) | Broadcast loudness (BS.1770 / R128), FFT/HPSS/WSOLA/GCC-PHAT/beat/key DSP, HDR BT.2100/BT.2390 & tone mapping, bilateral filtering, MSAC, SSIM, media containers & streaming protocols | [`REFERENCES.md`](https://github.com/nouoxu/xum/blob/main/REFERENCES.md) |
| [`xullm`](https://github.com/nouoxu/xullm) | Transformer, RoPE/YaRN, RMSNorm/SwiGLU, GQA, MLA, MoE, Mamba, Online Softmax/FlashAttention, PagedAttention, speculative decoding, T-MAC LUT-GEMM, LoRA/AdamW/PPO/DPO/GRPO, ViT/LLaVA, SentencePiece/BPE | [`REFERENCES.md`](https://github.com/nouoxu/xullm/blob/main/REFERENCES.md) |
| [`fatext`](https://github.com/minrang/fatext) | Ristretto255, Curve25519/Ed25519, Schnorr, LSAG/SAG ring signatures, ML-KEM & X-Wing, PQXDH/Double Ratchet, MLS/TreeKEM, CRDTs/`did:plc`, Kademlia DHT, formal security proofs | [`REFERENCES.md`](https://github.com/minrang/fatext/blob/main/REFERENCES.md) |
| [`fatext-cli`](https://github.com/minrang/fatext-cli) | Peer/agent/homeserver implementation of Fatext v4.2 cryptography, DHT, TLS 1.3 & ACME v2 | [`REFERENCES.md`](https://github.com/minrang/fatext-cli/blob/main/REFERENCES.md) |
| [`horizon`](https://github.com/nouoxu/horizon) | WHATWG HTML/DOM/URL/Fetch, W3C CSS, ECMA-262, WebCrypto, WebRTC (DTLS/SCTP/DCEP), Porter–Duff compositing, HTTP/1.1/2 caching, WOFF2/Brotli, image codecs & Unicode UAX #9/#14 | [`REFERENCES.md`](https://github.com/nouoxu/horizon/blob/main/REFERENCES.md) |
| [`forge`](https://github.com/nouoxu/forge) | Piece Table, Unicode UAX #11/#14/#29, UTF-8/GBK transcoding, SIMD `u8x16` byte scanning, HSL/sRGB color models, ChaCha20-Poly1305 AEAD input | [`REFERENCES.md`](https://github.com/nouoxu/forge/blob/main/REFERENCES.md) |
| [`prompt`](https://github.com/nouoxu/prompt) | ECMA-48, DEC VT500 state machine, XTerm/iTerm2 OSC 8/52/133/1337, Unicode UAX #11/#29, POSIX.1-2024 PTY & shell, Windows ConPTY, RFC 8439 AEAD input | [`REFERENCES.md`](https://github.com/nouoxu/prompt/blob/main/REFERENCES.md) |
| [`folio`](https://github.com/nouoxu/folio) | Inverted trigram search index, Roaring-style tag bitmasks, append-only WAL cache (`FolioIdx v1`), Unicode case-folding & CJK segmentation | [`REFERENCES.md`](https://github.com/nouoxu/folio/blob/main/REFERENCES.md) |
| [`assets`](https://github.com/nouoxu/assets) | SemVer 2.0.0, FIPS 180-4 (SHA-256), RFC 1951 (DEFLATE), RFC 1952 (GZIP), PKWARE ZIP APPNOTE, POSIX.1-2024 USTAR, XDG Base Directory | [`REFERENCES.md`](https://github.com/nouoxu/assets/blob/main/REFERENCES.md) |
| [`packages`](https://github.com/ripetap/packages) | RAG/GraphRAG/HNSW, ReAct, Ragas/Pass@k, Raft/ZAB/consistent hashing, HTTP/2/gRPC/WebSocket/DNS/SMTP/MQTT/AMQP, OTLP/Prometheus/MCP/A2A, Vulkan/Metal/CUDA | [`REFERENCES.md`](https://github.com/ripetap/packages/blob/main/REFERENCES.md) |
| [`xu-ui-design`](https://github.com/ripetap/xu-ui-design) | W3C WCAG 2.2, WAI-ARIA 1.2/APG, DTCG Design Tokens, IEC 61966-2-1 sRGB luminance, Oklab/OKLCH, SVG 2 | [`REFERENCES.md`](https://github.com/ripetap/xu-ui-design/blob/main/REFERENCES.md) |
| [`bench`](https://github.com/ripetap/bench) | Fleming & Wallace geometric-mean benchmark methodology, Benchmarks Game, NIST/IETF crypto workload standards | [`REFERENCES.md`](https://github.com/ripetap/bench/blob/main/REFERENCES.md) |
| [`xudl`](https://github.com/ripetap/xudl) | Vulkan/OpenGL/Metal/D3D12, Wayland/X11/AppKit/Win32, CoreAudio/WASAPI/ALSA/PulseAudio, USB-IF HID, SDL3 parity | [`REFERENCES.md`](https://github.com/ripetap/xudl/blob/main/REFERENCES.md) |
| [`xun`](https://github.com/ripetap/xun) | RFC 8259 (JSON), RFC 4648 (Base64), RFC 3339 (timestamps), RFC 3629 (UTF-8), SemVer 2.0.0 | [`REFERENCES.md`](https://github.com/ripetap/xun/blob/main/REFERENCES.md) |

## Xu 0.21.12 Module Audit Notes

Verified against [`ripetap/xu/REFERENCES.md`](https://github.com/ripetap/xu/blob/main/REFERENCES.md) for the `v0.21.12` release:

- **IEEE-754 Binary64 Finite Constant Folding**: IEEE Computer Society (2019), [*IEEE Std 754-2019*](https://doi.org/10.1109/IEEESTD.2019.8766229) — finite-to-finite binary64 constant folding in `src/xu/opt/opt_fold.xu`.
- **Narrowed Slice Element Range Propagation to GVN**: `src/xu/opt/opt_gvn_p7.xu` added alongside `opt_bounds_coalesce.xu` and `opt_slice_vrp.xu`.
- **Shared `XUPACK02` Installer Extraction**: `src/internal/setuppkg/extract.xu` mapped alongside `src/cmd/setup/pkg_archive.xu` for slim `xu-setup-stub` extraction.

## Xu 0.21.7 Module Audit Notes

Verified against [`ripetap/xu/REFERENCES.md`](https://github.com/ripetap/xu/blob/main/REFERENCES.md) for the `v0.21.7` release (159/159 mapped source paths exist):

- **On-Demand Software Crypto Split**: moved software crypto/ML-KEM routines out of `src/runtime/core/host.xu` into `src/runtime/core/host_crypto_sw.xu` (FIPS 180-4 / FIPS 203 ML-KEM mapping updated).
- **Retired Optimizer File Cleanup**: removed retired `src/xu/opt/opt_layout.xu` mapping from `ripetap/xu/REFERENCES.md`.
- **Scratch-Slice DSE & 4×32 Constant-Pack SLP**: `src/xu/opt/opt_local_ro_buf.xu` (`dss_caller_local_unread` 3-phase provenance convergence) and `src/xu/opt/opt_slp_v32.xu` (`SlpSide4x32` `kind = 3`).

## Xu 0.21.4 Module Audit Notes

Verified against [`ripetap/xu/REFERENCES.md`](https://github.com/ripetap/xu/blob/main/REFERENCES.md) for the `v0.21.4` release:

- **Interprocedural `.sret` Constant/VRP Summary Propagation**: `src/xu/opt/opt_sret_const_prop.xu` (split from `src/xu/opt/opt_local_const.xu`), paired with modular value-range/bounds-coalescing passes and MIR translation validation (`src/xu/opt/opt_pass_tv.xu`).
- **Universal `XUPACK02` Compressed Installer Packaging**: `src/cmd/setup/pkg_archive.xu` — lossless compression per Duda (2013) ANS / IETF RFC 8878 (Zstandard), RFC 7932 (Brotli), and RFC 1951 (DEFLATE).
- **Verified Self-Update (`#app/updater`, `cmd/update`)**: `src/app/updater/{host,install,stub,types}.xu` and `src/cmd/update/` — NIST [FIPS 180-4 (SHA-256)](https://csrc.nist.gov/pubs/fips/180-4/final), IETF [RFC 8032 (Ed25519)](https://www.rfc-editor.org/rfc/rfc8032) domain-separated `SHA256SUMS.sig` verification, and [Semantic Versioning 2.0.0](https://semver.org/).

## Archival Note

- [`xu-beta`](https://github.com/xu-language/xu-beta) (read-only archive) preserves the prior Xu v0.20.0 history and inline bibliography.
