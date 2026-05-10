# Every Engine Framework v0.1.0-alpha
### The ultimate "Swiss Army Knife" for Scoolcode Python(Optimized for Logiscool)

Every Engine Framework is a comprehensive utility library and framework designed to bridge the gap between visual block-based programming(On some platforms) and professional software engineering. It provides high-performance algorithms, data manipulation tools, and mathematical functions that are usually hidden or missing in the Scoolcode Python environment.

<div align="center">
  <img src="https://img.shields.io/badge/version-v0.1.0--alpha-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/environment-StageScript-orange?style=for-the-badge" alt="Environment">

  <br><br>

  <a href="https://github.com/tech-dot-bin/Every-Engine-Framework/issues">
    <img src="https://img.shields.io/badge/Report%20Bug-red?style=flat-square&logo=github" alt="Report Bug">
  </a>
  <a href="https://ko-fi.com/techdotbin">
    <img src="https://img.shields.io/badge/Donate%20to%20Ko--fi-F16061?style=flat-square&logo=ko-fi&logoColor=white" alt="Donate">
  </a>
</div>

<hr>

## Key Features

- **Advanced Data Processing:**
  - Full **Base64** Encoding & Decoding.
  - **Encryption** systems (Caesar Cipher with automatic reloop).
  - String & List manipulation tools (`substr`, `invert`, `extinde`, etc.).

- **Elite Sorting & Searching:**
  - **Stable Sort (Merge Sort):** High-performance recursive sorting that preserves element order.
  - **Partial Sort:** Efficiently find the top "K" elements (perfect for Leaderboards).
  - **Binary Search:** Ultra-fast searching in sorted lists ($O(log n)$).

- **Game Development Utilities:**
  - **Number Notation:** Automatically formats huge numbers (up to Quadragintillion) for Idle/Clicker games.
  - **Physics Math:** Distance calculation, angle reflection, midpoint, and magnitude.
  - **Camera Systems:** Advanced `camera_shake` with intensity and zoom controls.
  - **QoL Helpers:** `clamp`, `lerp`, `wrap`, `nearest_multiplier`, and more.

##  Getting Started

Simply add the `Every_Engine` actor to your project and call its methods.

### Example: Encryption
```python
secret_message = Every_Engine.encrypt("Hello World", 42)
# To decrypt:
original = Every_Engine.decrypt(secret_message, 42)
